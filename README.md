# Hệ thống Chấm Code C/C++ 📝

## Giới thiệu
Đây là một ứng dụng web được xây dựng bằng **Streamlit** để hỗ trợ sinh viên trong việc học lập trình C/C++. Hệ thống cung cấp các tính năng:

- ✅ **Kiểm tra cú pháp local** trước khi gửi chấm
- 🔍 **Chấm bài tự động** qua Judge0 CE API
- 🤖 **Phân tích lỗi bằng AI** (Gemini 2.5 Flash/Pro) với cơ sở tri thức lỗi từ Neo4j
- 📚 **Quản lý bài tập** từ cơ sở dữ liệu Neo4j
- 💾 **Lưu trữ test case** linh hoạt

---

## Yêu cầu hệ thống

### Phần mềm cần cài đặt:
- Python 3.8+
- GCC/G++ (để kiểm tra cú pháp local)
- Neo4j (để quản lý dữ liệu)

### Thư viện Python:
Xem file [requirements.txt](requirements.txt)

Cài đặt: `pip install -r requirements.txt`

---

## Cấu hình

### 1. Cấu hình API Key (Streamlit Secrets)

Tạo file `.streamlit/secrets.toml` với nội dung:

```toml
GOOGLE_API_KEY = "your_gemini_api_key_here"
NEO4J_URI = "neo4j+s://your-neo4j-uri"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "your_password"
```

### 2. Cấu hình biên dịch

Kiểm tra trình biên dịch GCC/G++ đã được cài đặt:
```bash
gcc --version
g++ --version
```

---

## Hướng dẫn sử dụng

### **Phiên bản chính (app_main.py)**

1. **Chạy ứng dụng:**
   ```bash
   streamlit run app_main.py
   ```

2. **Giao diện chính:**
   - **Sidebar (Trái):** Chọn Topic (chủ đề) → Chọn Problem (bài toán)
   - **Tabs (Trên):** 
     - 🖥️ **Code & Đề bài:** Nhập code C/C++, quản lý test case
     - 📊 **Kết quả:** Xem kết quả chấm bài từ Judge0
     - 🤖 **Trợ lý LLM:** Nhận giải thích lỗi từ AI

3. **Quy trình làm bài:**

   **Bước 1:** Chọn bài toán
   - Chọn Topic từ sidebar trái
   - Chọn Problem cụ thể
   - Xem đề bài trong expander

   **Bước 2:** Nhập code
   - Dán code C/C++ vào ô text area "Code & Đề bài"
   - Code sẽ tự động lưu trong session state

   **Bước 3:** Tạo test case
   - Nhấn "➕ Thêm Test Case" để tạo test case mới
   - Nhập Input (dữ liệu đầu vào)
   - Nhập Expected Output (kết quả mong đợi)
   - Có thể xóa test case bằng nút 🗑️

   **Bước 4:** Chấm bài
   - Nhấn nút "🚀 Chấm bài với Judge0 CE"
   - Hệ thống sẽ:
     1. Kiểm tra cú pháp cục bộ (GCC)
     2. Gửi từng test case đến Judge0 CE
     3. Hiển thị kết quả ở tab "📊 Kết quả"

   **Bước 5:** Yêu cầu AI phân tích (Nếu có lỗi)
   - Vào tab "🤖 Trợ lý LLM"
   - Nhấn "🤖 Yêu cầu LLM phân tích code"
   - AI sẽ phân tích lỗi dựa trên:
     - Mô tả bài toán
     - Code của bạn
     - Kết quả test case
     - Cơ sở tri thức lỗi từ Neo4j

4. **Hiểu kết quả:**
   - ✅ **Accepted:** Code chạy đúng trên test case này
   - ❌ **Wrong Answer:** Output không khớp với expected
   - 🔴 **Compilation Error:** Lỗi cú pháp
   - 🕒 **Time Limit Exceeded:** Code chạy quá lâu

---

### **Phiên bản beta (app_beta.py)**

Phiên bản đơn giản hơn, chỉ cần nhập code và test case:

1. **Chạy:**
   ```bash
   streamlit run app_beta.py
   ```

2. **Cách sử dụng:**
   - Chọn ngôn ngữ (C/C++) ở sidebar
   - Nhập Input/Expected Output
   - Dán code vào ô text area
   - Nhấn "Chạy & Chấm"
   - Xem kết quả và phân tích từ Gemini

3. **Đặc điểm:**
   - Kiểm tra cú pháp local trước (GCC/G++)
   - Tự động gọi Gemini để giải thích lỗi nếu compile fail
   - Gửi Judge0 nếu compile thành công

---

## Cấu trúc dữ liệu

### Neo4j Graph Database:

```
Topic (Chủ đề)
  ├─ HAS_PROBLEM ──> Problem (Bài toán)
  │                    ├─ HAS_SOLUTION ──> Solution
  │                    └─ HAS_TEST_CASE ──> TestCase
  └─ (Không liên kết trực tiếp)

Error (Lỗi chuẩn)
  ├─ name: tên lỗi
  ├─ description: mô tả chi tiết
  ├─ example: ví dụ code lỗi
```

### File cấu hình:

- [neo4j_client.py](neo4j_client.py): Kết nối Neo4j, lấy dữ liệu
- [prompt.py](prompt.py): Tạo system prompt & user prompt cho LLM
- [requirements.txt](requirements.txt): Danh sách thư viện

---

## Cách hoạt động của từng module

### **[app_main.py](app_main.py)** (Chính)
- Tích hợp Neo4j + Judge0 + Gemini
- Gọi [`get_topics()`](neo4j_client.py), [`get_problems_by_topic()`](neo4j_client.py), [`get_all_errors()`](neo4j_client.py)
- Gọi hàm [`call_gemini_analyzer()`](app_main.py) với prompt từ [prompt.py](prompt.py)

### **[neo4j_client.py](neo4j_client.py)**
- Cung cấp các hàm:
  - [`get_topics()`](neo4j_client.py): Lấy danh sách chủ đề
  - [`get_problems_by_topic(topic_id)`](neo4j_client.py): Lấy bài toán theo chủ đề
  - [`get_solution(problem_id)`](neo4j_client.py): Lấy giải pháp mẫu
  - [`get_all_errors()`](neo4j_client.py): Lấy cơ sở tri thức lỗi

### **[prompt.py](prompt.py)**
- [`get_system_prompt()`](prompt.py): Tạo hướng dẫn cho LLM (strict mode)
- [`get_user_prompt(...)`](prompt.py): Tạo prompt với error knowledge base

### **[app_beta.py](app_beta.py)** (Beta)
- Phiên bản đơn giản, local compile check trước
- Hàm [`local_compile_check()`](app_beta.py): Kiểm tra cú pháp GCC/G++ cục bộ
- Hàm [`analyze_with_gemini()`](app_beta.py): Gọi Gemini để phân tích lỗi

---

## Xử lý lỗi thường gặp

### ❌ "Lỗi cấu hình Gemini"
**Giải pháp:** Kiểm tra `GOOGLE_API_KEY` trong `.streamlit/secrets.toml`

### ❌ "Neo4j không có dữ liệu Topic nào!"
**Giải pháp:** Đảm bảo Neo4j đang chạy và đã tạo dữ liệu Topics

### ❌ "gcc: command not found"
**Giải pháp:** Cài đặt GCC: `apt-get install build-essential` (Linux) hoặc download MinGW (Windows)

### ❌ "Timeout khi chấm bài"
**Giải pháp:** Code có vòng lặp vô hạn hoặc quá phức tạp

---

## Cải tiến trong tương lai

- [ ] Hỗ trợ nhiều ngôn ngữ lập trình
- [ ] Lưu lịch sử submission
- [ ] Bảng xếp hạng (leaderboard)
- [ ] Hỗ trợ offline mode
- [ ] UI/UX tối ưu cho di động

---

## Liên hệ & Hỗ trợ

Nếu gặp vấn đề, kiểm tra:
- File log ở terminal Streamlit
- Cấu hình `.streamlit/secrets.toml`
- Trạng thái Neo4j & Judge0 API

---

**Cập nhật lần cuối:** 26/11/2025
**Phiên bản:** 1.0
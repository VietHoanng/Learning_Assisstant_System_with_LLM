import streamlit as st
import pandas as pd
import time

# --- Cấu hình trang (Page Config) ---
st.set_page_config(layout="wide", page_title="Hệ thống chấm code")

# ==================================
# 1. DỮ LIỆU GIẢ LẬP (MOCK DATA)
# ==================================

# Giả lập dữ liệu lấy từ Neo4j
PROBLEM_DATABASE = {
    "problem_1": {
        "name": "Bài 1: Tổng hai số",
        "description": """
Viết chương trình nhập vào hai số nguyên $A$ và $B$ từ đầu vào chuẩn.
In ra tổng của hai số đó.

**Ràng buộc:**
* $1 \le A \le 1,000$
* $1 \le B \le 1,000$

**Ví dụ:**
```
Input:
5 10

Output:
15
```
        """
    },
    "problem_2": {
        "name": "Bài 2: Tìm số lớn nhất",
        "description": """
Viết chương trình nhập vào 3 số nguyên $A$, $B$, và $C$.
In ra số lớn nhất trong 3 số.

**Ví dụ:**
```
Input:
10 5 20

Output:
20
```
        """
    }
}

# Giả lập code có lỗi để demo
MOCK_CODE_WITH_ERROR = """#include <iostream>

int main() {
    int a, b;
    std::cin >> a >> b;
    std::coutt << a + b; // Cố tình gõ sai 'cout'
    return 0;
}
"""

# Giả lập các kết quả trả về
MOCK_COMPILE_ERROR = """
main.cpp: In function 'int main()':
main.cpp:6:5: error: 'coutt' was not declared in this scope
     std::coutt << a + b; // Cố tình gõ sai 'cout'
     ^~~~~
main.cpp:6:5: note: 'std::cout' is provided by <iostream>; did you mean 'std::cout'?
"""

MOCK_LLM_RESPONSE = """
### 1. Giải thích lỗi
Lỗi này ("'coutt' was not declared in this scope") có nghĩa là trình biên dịch không thể tìm thấy một hàm hoặc đối tượng nào có tên là `coutt` trong phạm vi (scope) `std`. 
Nguyên nhân phổ biến nhất là do **gõ nhầm tên**.

### 2. Hướng dẫn sửa lỗi (Từng bước)
1.  **Xác định vị trí:** Lỗi xảy ra ở dòng 6, trong file `main.cpp`.
    ```cpp
    std::coutt << a + b; // <-- Lỗi ở đây
    ```
2.  **Phân tích:** Đối tượng chuẩn trong C++ để in ra màn hình (console) là `std::cout`, không phải `std::coutt`. Bạn đã vô tình gõ thêm một chữ 't'.
3.  **Cách sửa:** Bạn chỉ cần xóa chữ 't' thừa đi.

    **Code sai:**
    ```cpp
    std::coutt << a + b;
    ```
    **Code đúng:**
    ```cpp
    std::cout << a + b;
    ```
"""

MOCK_JUDGE_RESULTS_PASS = {
    "Test Case": ["#1", "#2", "#3"],
    "Trạng thái": ["✅ Accepted", "✅ Accepted", "✅ Accepted"],
    "Thời gian (s)": [0.01, 0.02, 0.01],
    "Bộ nhớ (MB)": [2.4, 2.4, 2.4]
}

MOCK_JUDGE_RESULTS_FAIL = {
    "Test Case": ["#1", "#2", "#3"],
    "Trạng thái": ["✅ Accepted", "❌ Wrong Answer", "✅ Accepted"],
    "Thời gian (s)": [0.01, 0.02, 0.01],
    "Bộ nhớ (MB)": [2.4, 2.5, 2.4]
}



# ==================================
# 2. KHỞI TẠO SESSION STATE
# ==================================
# Đây là bước quan trọng để lưu trữ trạng thái
if 'compile_error' not in st.session_state:
    st.session_state.compile_error = None  # Lưu lỗi biên dịch
if 'judge_results' not in st.session_state:
    st.session_state.judge_results = None  # Lưu kết quả chấm
if 'llm_response' not in st.session_state:
    st.session_state.llm_response = None  # Lưu phản hồi của LLM

# ==================================
# 3. SIDEBAR (Cấu hình)
# ==================================
st.sidebar.title("🚀 Cấu hình bài toán")
st.sidebar.markdown("---")

problem_name_list = {pid: pinfo["name"] for pid, pinfo in PROBLEM_DATABASE.items()}

selected_problem_id = st.sidebar.selectbox(
    "Chọn bài toán:",
    options=list(problem_name_list.keys()),
    format_func=lambda x: problem_name_list[x]
)

compiler = st.sidebar.selectbox(
    "Chọn trình biên dịch:",
    ("GNU G++17", "GNU GCC C11", "GNU G++20")
)

st.sidebar.markdown("---")
st.sidebar.info("Hệ thống sử dụng Neo4j, Judge CE và LLM.")

# ==================================
# 4. MAIN AREA (Tiêu đề chính)
# ==================================
st.title("Hệ thống Chấm Code C/C++ 📝")
selected_problem_info = PROBLEM_DATABASE[selected_problem_id]
st.caption(f"Đang chọn: **{selected_problem_info['name']}** với trình biên dịch **{compiler}**")

# ==================================
# 5. TABS (Code, Kết quả, LLM)
# ==================================
tab_code, tab_result, tab_llm = st.tabs([
    "🖥️ Code & Đề bài",
    "📊 Kết quả",
    "🤖 Trợ lý LLM"
])

# --- TAB 1: CODE & ĐỀ BÀI ---
with tab_code:
    # Mục xem thông tin bài toán (lấy từ Neo4j)
    with st.expander("Nhấn để xem chi tiết đề bài", expanded=True):
        st.subheader(f"Đề bài: {selected_problem_info['name']}")
        st.markdown(selected_problem_info['description'])

    st.markdown("---")

    col_code, col_testcase = st.columns(2)

    with col_code:
        st.subheader("Nhập Source Code")
        source_code = st.text_area(
            "Dán code của bạn vào đây:",
            value=MOCK_CODE_WITH_ERROR,
            height=400,
            key="source_code_input"
        )

    with col_testcase:
        st.subheader("Nhập Test Case (Input)")
        test_case_input = st.text_area(
            "Nhập input để chạy thử (trước khi chấm):",
            value="5 10",
            height=400
        )

    # Nút bấm để chạy
    if st.button("Kiểm tra biên dịch & Chấm bài", type="primary", use_container_width=True):
        
        # Reset trạng thái cũ
        st.session_state.compile_error = None
        st.session_state.judge_results = None
        st.session_state.llm_response = None
        
        with st.spinner("Đang biên dịch và chấm bài..."):
            time.sleep(1) # Giả lập thời gian chạy
            
            # -------------------------------------------------
            # LOGIC GIẢ LẬP (Thay thế bằng code thật của bạn)
            # -------------------------------------------------
            
            # 1. Giả lập kiểm tra biên dịch (local)
            # Chúng ta giả lập: nếu code chứa "coutt" thì biên dịch lỗi
            if "coutt" in source_code:
                # Biên dịch lỗi
                st.session_state.compile_error = MOCK_COMPILE_ERROR
                
                # 2a. Giả lập gọi LLM khi có lỗi
                st.session_state.llm_response = MOCK_LLM_RESPONSE
                
            else:
                # Biên dịch thành công
                # 2b. Giả lập gọi API Judge CE
                
                # Giả lập: nếu code chứa "Wrong" thì chấm sai
                if "Wrong" in source_code:
                    st.session_state.judge_results = MOCK_JUDGE_RESULTS_FAIL
                else:
                    st.session_state.judge_results = MOCK_JUDGE_RESULTS_PASS
            
            # -------------------------------------------------
            # (Kết thúc logic giả lập)
            # -------------------------------------------------

        st.success("Hoàn tất! Vui lòng kiểm tra các tab kết quả.")


# --- TAB 2: KẾT QUẢ ---
with tab_result:
    st.subheader("Kết quả")

    # Chỉ hiển thị nếu có lỗi biên dịch
    if st.session_state.compile_error:
        st.error("❌ Biên dịch thất bại!")
        st.write("Chi tiết lỗi (local):")
        st.code(st.session_state.compile_error, language="bash")
        st.info("Lỗi đã được gửi đến LLM. Vui lòng xem tab **'🤖 Trợ lý LLM'**.")

    # Chỉ hiển thị nếu có kết quả chấm (tức là biên dịch thành công)
    elif st.session_state.judge_results:
        st.success("✅ Biên dịch thành công!")
        st.write("Kết quả chấm (Judge CE):")
        
        df = pd.DataFrame(st.session_state.judge_results)
        st.dataframe(df, use_container_width=True)
        
        # Tính toán kết quả chung
        if "❌ Wrong Answer" in df["Trạng thái"].values:
            st.warning("Kết quả chung: Wrong Answer")
        elif "🕒 Time Limit Exceeded" in df["Trạng thái"].values:
            st.warning("Kết quả chung: Time Limit Exceeded")
        else:
            st.balloons()
            st.success("Kết quả chung: Accepted")

    # Trạng thái mặc định
    else:
        st.info("Nhấn nút 'Kiểm tra biên dịch & Chấm bài' ở tab 'Code & Đề bài' để bắt đầu.")


# --- TAB 3: TRỢ LÝ LLM ---
with tab_llm:
    st.subheader("🤖 Trợ lý AI - Giải thích lỗi biên dịch")

    # Chỉ hiển thị nếu LLM đã có phản hồi
    if st.session_state.llm_response:
        st.info(f"Đang phân tích lỗi: `{st.session_state.compile_error.splitlines()[2]}`")
        st.markdown("---")
        
        # Hiển thị kết quả từ LLM
        st.markdown(st.session_state.llm_response)
        
        st.warning("Lưu ý: Đây là nội dung được tạo bởi AI và chỉ mang tính chất tham khảo.")

    # Trạng thái mặc định
    else:
        st.info("Khi có lỗi biên dịch, giải thích của AI sẽ tự động xuất hiện ở đây.")
import streamlit as st
import pandas as pd
import requests
import time

# === THÊM MỚI: Import thư viện Gemini ===
import google.generativeai as genai

# === Import Neo4j client ===
from neo4j_client import (
    get_topics,
    get_problems_by_topic,
    get_solution,
    get_all_errors
)
from prompt import get_system_prompt, get_user_prompt

# =============================
# CONFIG
# =============================
JUDGE0_URL = "https://ce.judge0.com/submissions"
JUDGE0_GET_URL = "https://ce.judge0.com/submissions/{}"
HEADERS = {"Content-Type": "application/json"}

# Language ID mapping
LANGUAGE_IDS = {
    "GNU G++17": 54,
    "GNU GCC C11": 50,
    "GNU G++20": 90
}

st.set_page_config(layout="wide", page_title="Hệ thống chấm code")

# === THÊM MỚI: Cấu hình Gemini ===
try:
    # Lấy API key từ Streamlit secrets (Bạn cần thêm key này vào secrets của app)
    # Ví dụ: GOOGLE_API_KEY = "..."
    GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]
    genai.configure(api_key=GOOGLE_API_KEY)
    GEMINI_MODEL = "gemini-2.5-pro"
except Exception as e:
    st.error(f"Lỗi cấu hình Gemini: Vui lòng kiểm tra GOOGLE_API_KEY trong Streamlit secrets. Lỗi: {e}")
    st.stop()


# =============================
# HELPER FUNCTIONS (LLM)
# =============================

# === THÊM MỚI: Hàm gọi LLM để phân tích ===
@st.cache_data(show_spinner="🤖 Trợ lý LLM đang phân tích code...")

def call_gemini_analyzer(problem_desc: str, user_code: str, run_results: dict):
    # 1. Format kết quả chạy (Giữ nguyên)
    try:
        results_df = pd.DataFrame(run_results)
        results_summary = results_df[["Test Case", "Status", "User Output", "Expected", "Message"]].to_markdown(index=False)
        
        # Logic check accepted giữ nguyên...
        has_errors = any(status != "Accepted" for status in results_df["Status"])
        if not has_errors:
             return "🎉 **Tuyệt vời!** Code của bạn đã qua tất cả các test case."
             
    except Exception as e:
        results_summary = f"Lỗi format kết quả: {e}"

    # 2. === LẤY DỮ LIỆU LỖI TỪ NEO4J ===
    try:
        # Lấy danh sách lỗi để làm context cho LLM
        error_db = get_all_errors() 
    except Exception as e:
        st.warning(f"Không lấy được dữ liệu lỗi từ DB: {e}")
        error_db = []

    # 3. Tạo System Prompt (Đã cập nhật strict mode)
    system_prompt = get_system_prompt()

    # 4. Tạo User Prompt (Truyền thêm error_db)
    user_prompt = get_user_prompt(
        problem_desc=problem_desc, 
        user_code=user_code, 
        results_summary=results_summary,
        error_db_list=error_db # <--- Truyền tham số mới
    )
    
    # 5. Gọi model (Giữ nguyên)
    try:
        model = genai.GenerativeModel(
            model_name=GEMINI_MODEL,
            system_instruction=system_prompt
        )
        response = model.generate_content(user_prompt)
        return response.text
    except Exception as e:
        return f"❌ Lỗi khi gọi Gemini: {str(e)}"


# ==================================
# 1. LẤY DỮ LIỆU TỪ NEO4J
# ==================================
topics = get_topics()
topic_dict = {t["name"]: t["id"] for t in topics}

if not topics:
    st.error("⚠ Neo4j không có dữ liệu Topic nào!")
    st.stop()


# ==================================
# 2. SESSION STATE
# ==================================
defaults = {
    'compile_error': None,
    'judge_results': None,
    'llm_response': None, # Đây là nơi lưu kết quả từ LLM
    'testcases': [{"input": "", "expected": ""}]
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==================================
# 3. SIDEBAR — CHỌN TOPIC & PROBLEM
# ==================================
st.sidebar.title("🚀 Cấu hình bài toán")
st.sidebar.markdown("---")

selected_topic_name = st.sidebar.selectbox("Chọn chủ đề (Topic):", list(topic_dict.keys()))
selected_topic_id = topic_dict[selected_topic_name]

problems = get_problems_by_topic(selected_topic_id)
problem_dict = {p["name"]: p for p in problems}

if not problems:
    st.warning("Topic này chưa có Problem nào.")
    st.stop()

selected_problem_name = st.sidebar.selectbox("Chọn bài toán:", list(problem_dict.keys()))
selected_problem = problem_dict[selected_problem_name]
# Lấy solution_data (chứa code mẫu) để đưa cho LLM
solution_data = get_solution(selected_problem["id"])

compiler = st.sidebar.selectbox("Chọn trình biên dịch:", list(LANGUAGE_IDS.keys()))
language_id = LANGUAGE_IDS[compiler]

st.sidebar.markdown("---")
st.sidebar.info("Hệ thống dùng Neo4j + Judge0 CE + LLM.")


# ==================================
# 4. MAIN UI
# ==================================
st.title("Hệ thống Chấm Code C/C++ 📝")
st.caption(f"Đang chọn: **{selected_problem_name}** — Compiler: **{compiler}**")

tab_code, tab_result, tab_llm = st.tabs(["🖥️ Code & Đề bài", "📊 Kết quả", "🤖 Trợ lý LLM"])


# ================================
# 5. TAB CODE
# ================================
with tab_code:
    with st.expander("📘 Xem đề bài", expanded=True):
        st.subheader("🧩 Đề bài")
        st.markdown(selected_problem["description"])
        if selected_problem.get("example"):
            st.code(selected_problem["example"], language="text")

    st.markdown("---")
    col_code, col_testcase = st.columns(2)

    with col_code:
        st.subheader("✍ Nhập Source Code")
        source_code = st.text_area(
            "Dán code của bạn vào đây:",
            height=400,
            key="source_code_input", # Key này rất quan trọng để lấy lại code
            placeholder="// Viết code C/C++ ở đây..."
        )

    with col_testcase:
        st.subheader("🧪 Test Case")
        for idx, tc in enumerate(st.session_state.testcases):
            st.write(f"### Test Case #{idx+1}")
            tc["input"] = st.text_area(f"Input #{idx+1}", tc["input"], key=f"tc_in_{idx}", height=100)
            tc["expected"] = st.text_area(f"Expected Output #{idx+1}", tc["expected"], key=f"tc_out_{idx}", height=100)
            if st.button("🗑️ Xóa", key=f"del_{idx}"):
                st.session_state.testcases.pop(idx)
                st.rerun()
            st.markdown("---")

        if st.button("➕ Thêm Test Case"):
            st.session_state.testcases.append({"input": "", "expected": ""})
            st.rerun()

    if st.button("🚀 Chấm bài với Judge0 CE", type="primary", use_container_width=True):
        # === CHỈNH SỬA: Reset LLM response khi chấm lại ===
        st.session_state.compile_error = None
        st.session_state.judge_results = None
        st.session_state.llm_response = None # Quan trọng: Xóa kết quả LLM cũ

        if not source_code.strip():
            st.error("⚠ Vui lòng nhập source code!")
            st.stop()

        if not any(tc["input"].strip() or tc["expected"].strip() for tc in st.session_state.testcases):
            st.error("⚠ Vui lòng nhập ít nhất 1 test case!")
            st.stop()

        with st.spinner("⏳ Đang gửi đến Judge0 CE..."):
            results = {
                "Test Case": [], "Status": [], "User Output": [], "Expected": [], "Time (s)": [], "Memory (KB)": [], "Message": []
            }

            for i, tc in enumerate(st.session_state.testcases):
                if not tc["input"].strip() and not tc["expected"].strip():
                    continue

                # === Bước 1: Tạo submission ===
                payload = {
                    "source_code": source_code,
                    "language_id": language_id,
                    "stdin": tc["input"],
                    "expected_output": tc["expected"]
                }

                try:
                    response = requests.post(JUDGE0_URL, headers=HEADERS, json=payload, timeout=10)
                    if response.status_code != 201:
                        st.error(f"Lỗi tạo submission: {response.status_code}")
                        results["Test Case"].append(f"#{i+1}")
                        results["Status"].append("Error")
                        results["User Output"].append("")
                        results["Expected"].append(tc["expected"])
                        results["Time (s)"].append("-")
                        results["Memory (KB)"].append("-")
                        results["Message"].append(f"HTTP {response.status_code}")
                        continue

                    token = response.json()["token"]

                    # === Bước 2: Lấy kết quả (poll) ===
                    for _ in range(15):  # Tối đa 15 lần thử
                        time.sleep(1)
                        result_resp = requests.get(JUDGE0_GET_URL.format(token), headers=HEADERS)
                        if result_resp.status_code != 200:
                            time.sleep(1)
                            continue

                        data = result_resp.json()
                        status_id = data.get("status", {}).get("id")

                        # Status ID: 1,2 = Processing, 3 = Accepted, 4 = Wrong Answer, 6 = Compilation Error, etc.
                        if status_id in [1, 2]:
                            continue  # Đang xử lý
                        break
                    else:
                        data = {"stdout": "", "stderr": "Timeout", "status": {"description": "Timeout"}}

                    # Xử lý kết quả
                    stdout = (data.get("stdout") or "").strip()
                    stderr = (data.get("stderr") or "").strip() # === Lấy cả stderr ===
                    expected = tc["expected"].strip()
                    status_desc = data.get("status", {}).get("description", "Unknown")
                    time_used = data.get("time") or "0"
                    memory_used = data.get("memory") or "0"

                    # So sánh output
                    if status_id == 6:  # Compilation Error
                        user_status = "Compilation Error"
                        message = stderr
                    elif status_id == 3: # Accepted (Judge0 trả về)
                        user_status = "Accepted"
                        message = ""
                    else: # Wrong Answer hoặc các lỗi khác (Runtime Error, TLE)
                        user_status = status_desc # Dùng mô tả của Judge0
                        message = stderr if stderr else ""

                    results["Test Case"].append(f"#{i+1}")
                    results["Status"].append(user_status)
                    results["User Output"].append(stdout)
                    results["Expected"].append(expected)
                    results["Time (s)"].append(time_used)
                    results["Memory (KB)"].append(memory_used)
                    # === CHỈNH SỬA: Ghi lại message lỗi chi tiết ===
                    results["Message"].append(message) 

                except Exception as e:
                    results["Test Case"].append(f"#{i+1}")
                    results["Status"].append("Error")
                    results["User Output"].append("")
                    results["Expected"].append(tc["expected"])
                    results["Time (s)"].append("-")
                    results["Memory (KB)"].append("-")
                    results["Message"].append(str(e))

            st.session_state.judge_results = results

        st.success("🎉 Chấm xong! Xem tab Kết quả và tab Trợ lý LLM.")
        st.rerun()


# ================================
# TAB KẾT QUẢ
# ================================
with tab_result:
    st.subheader("📊 Kết quả chấm bài")

    if st.session_state.judge_results:
        df = pd.DataFrame(st.session_state.judge_results)
        st.dataframe(df, use_container_width=True)

        # Tổng kết
        total = len(df)
        accepted_df = df[df["Status"] == "Accepted"]
        accepted = len(accepted_df)
        
        st.metric("Tổng test", total)
        st.metric("Accepted", accepted, delta=f"{accepted}/{total}")
    else:
        st.info("Chưa có kết quả. Hãy nhấn 'Chấm bài' ở tab Code.")


# ================================
# TAB LLM (CHỈ CHẠY KHI YÊU CẦU)
# ================================
with tab_llm:
    st.subheader("🤖 Trợ lý LLM phân tích code")

    if not st.session_state.judge_results:
        st.info("Chưa có kết quả. Hãy nhấn 'Chấm bài' ở tab Code để LLM phân tích.")
    else:
        # Nút này sẽ kích hoạt việc gọi LLM
        if st.button("🤖 Yêu cầu LLM phân tích code", type="primary", use_container_width=True):
            
            # Xóa cache cũ (nếu có) để đảm bảo phân tích mới nhất
            call_gemini_analyzer.clear()
            
            # Lấy code của giải pháp mẫu (nếu có)
            solution_code = solution_data.get("code", "// Không có code mẫu trong CSDL.")
            
            # Lấy code của người dùng từ session state (dùng key của text_area)
            user_code = st.session_state.get("source_code_input", "")
            
            if not user_code:
                st.error("Không tìm thấy code của bạn (st.session_state.source_code_input) để phân tích.")
                # Dừng xử lý nếu không có code
                st.session_state.llm_response = None 
            else:
                # Gọi hàm phân tích (hàm này đã được cache, nhưng ta đã clear cache)
                analysis = call_gemini_analyzer(
                    problem_desc=selected_problem["description"],
                    user_code=user_code,
                    run_results=st.session_state.judge_results,
                    # correct_solution_code=solution_code
                )
                # Lưu kết quả phân tích vào session state
                st.session_state.llm_response = analysis
                
                # Không cần st.rerun() ở đây, Streamlit sẽ tự động chạy lại 
                # và hiển thị kết quả ở khối st.markdown(st.session_state.llm_response) bên dưới.

        # Hiển thị kết quả phân tích nếu nó tồn tại trong session state
        if st.session_state.llm_response:
            st.markdown("---")
            st.subheader("Kết quả phân tích từ LLM")
            st.markdown(st.session_state.llm_response)
# app.py
import streamlit as st
import subprocess
import tempfile
import os
import requests
import time
import re
import google.generativeai as genai

# === GEMINI CONFIG ===
GENAI_API_KEY = "xxx"  # hoặc ghi trực tiếp
genai.configure(api_key=GENAI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


# === CẤU HÌNH ===
JUDGE0_API_URL = "https://ce.judge0.com"  # hoặc localhost:3000 nếu tự host
LANGUAGES = {"C": 50, "C++": 54}
COMPILERS = {"C": "gcc", "C++": "g++"}

# === GIAO DIỆN ===
st.set_page_config(page_title="Chấm Code C/C++", layout="wide")
st.title("Chấm Code C/C++ – Pre-check Local")
st.caption("Kiểm tra lỗi cú pháp local trước → Gửi API chỉ khi OK")

# Sidebar
with st.sidebar:
    st.header("Cấu hình")
    language = st.selectbox("Ngôn ngữ", options=list(LANGUAGES.keys()))
    lang_id = LANGUAGES[language]
    compiler = COMPILERS[language]

    st.markdown("### Test Case")
    stdin = st.text_area("Input (stdin)", value="5\n10", height=100)
    expected_output = st.text_area("Expected Output", value="15", height=80)

# Main
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### Code")
    default_code = {
        "C": '#include <stdio.h>\nint main() {\n    long long a, b;\n    scanf("%lld %lld", &a, &b);\n    printf("%lld\\n", a + b);\n    return 0;\n}',
        "C++": '#include <iostream>\nusing namespace std;\nint main() {\n    long long a, b;\n    cin >> a >> b;\n    cout << a + b << endl;\n    return 0;\n}'
    }
    source_code = st.text_area("Viết code ở đây", value=default_code[language], height=450)

with col2:
    st.markdown("### Kết quả")
    result_placeholder = st.empty()
    run_button = st.button("Chạy & Chấm", type="primary", use_container_width=True)

# === HÀM: LOCAL COMPILE CHECK ===
def local_compile_check(source_code, language):
    compiler = "gcc" if language == "C" else "g++"
    suffix = ".c" if language == "C" else ".cpp"

    with tempfile.NamedTemporaryFile(mode='w', suffix=suffix, delete=False) as f:
        f.write(source_code)
        filepath = f.name

    try:
        result = subprocess.run(
            [compiler, filepath, "-o", "/dev/null", "-Wall", "-Wextra"],
            capture_output=True,
            text=True,
            timeout=10
        )
        os.unlink(filepath)
        if result.returncode != 0:
            return False, result.stderr
        return True, None
    except Exception as e:
        os.unlink(filepath)
        return False, f"Lỗi hệ thống: {e}"

# === HÀM: GỬI API (chỉ khi compile OK) ===
def submit_to_api(source_code, lang_id, stdin):
    url = f"{JUDGE0_API_URL}/submissions"
    payload = {
        "source_code": source_code,
        "language_id": lang_id,
        "stdin": stdin,
        "cpu_time_limit": 5,
        "memory_limit": 128000
    }
    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=15)
        if response.status_code != 201:
            return None, f"API lỗi: {response.status_code}"
        token = response.json()["token"]

        for _ in range(15):
            time.sleep(1)
            r = requests.get(f"{url}/{token}", headers=headers, params={"base64_encoded": "false"})
            if r.status_code != 200:
                continue
            data = r.json()
            if data["status"]["id"] not in [1, 2]:
                return data, None
        return None, "Timeout"
    except Exception as e:
        return None, f"Lỗi mạng: {e}"

# === HÀM: TRÍCH XUẤT LỖI ===
def extract_errors(stderr, source_lines):
    errors = []
    pattern = re.compile(r".*?:(\d+):(?:(\d+):)?\s*(error|warning):\s*(.+)", re.IGNORECASE)
    for line in stderr.strip().split('\n'):
        match = pattern.match(line)
        if match:
            line_no = int(match.group(1))
            code_line = source_lines[line_no - 1].rstrip() if 1 <= line_no <= len(source_lines) else ""
            errors.append({
                "line": line_no,
                "message": match.group(4),
                "code_line": code_line
            })
    return errors

def analyze_with_gemini(code, compile_err):
    prompt = f"""
Bạn là chuyên gia C/C++ và trình biên dịch. Hãy phân tích lỗi biên dịch dưới đây và hướng dẫn sửa chi tiết.

--- CODE ---
{code}

--- GCC ERROR ---
{compile_err}

Yêu cầu:
1. Giải thích nguyên nhân từng lỗi.
2. Gợi ý sửa lỗi cụ thể.
3. Nếu có thể, tạo phiên bản "code đã sửa" (không giải thích trong code).
4. Trả về theo cấu trúc sau:

PHÂN TÍCH:
<text>

GỢI Ý SỬA:
<text>

CODE ĐÃ SỬA:
<code>
    """

    try:
       response = model.generate_content(prompt)
       return response.text, None
    except Exception as e:
       return None, f"Lỗi Gemini: {e}"


# === CHẠY ===
if run_button:
    if not source_code.strip():
        st.error("Nhập code!")
    else:
        with result_placeholder.container():
            with st.spinner("Kiểm tra cú pháp local..."):
                compile_ok, compile_err = local_compile_check(source_code, language)

            # =================================================================
            #  TRƯỜNG HỢP COMPILER LỖI → HIỂN THỊ LỖI + GỬI GEMINI PHÂN TÍCH
            # =================================================================
            if not compile_ok:
                st.error("**Lỗi biên dịch (Local GCC)**")

                source_lines = source_code.splitlines()
                errors = extract_errors(compile_err, source_lines)

                # Hiển thị danh sách lỗi dòng cụ thể
                for i, err in enumerate(errors, 1):
                    with st.expander(f"**Lỗi {i}: Dòng {err['line']}**"):
                        if err["code_line"]:
                            st.code(err["code_line"], language=language.lower())
                        st.markdown(f"**Thông báo:** `{err['message']}`")

                # Hiển thị toàn bộ stderr
                st.code(compile_err, language="text")

                # ---------------- GEMINI 2.5 FLASH ----------------
                st.markdown("## 🤖 Phân tích lỗi bằng Gemini 2.5 Flash")
                with st.spinner("Đang phân tích lỗi..."):
                    llm_text, llm_err = analyze_with_gemini(source_code, compile_err)
                if llm_err:
                    st.error(llm_err)
                else:
                    # Tách phần CODE ĐÃ SỬA nếu có
                    parts = llm_text.split("CODE ĐÃ SỬA:")
                    analysis_section = parts[0] if len(parts) >= 1 else ""
                    patched_code = parts[1].strip() if len(parts) >= 2 else ""

                    # Hiển thị phân tích
                    st.markdown("### 🧠 Phân tích chi tiết")
                    st.write(analysis_section)

                    # Hiển thị code đã sửa nếu Gemini có tạo
                    if patched_code:
                        st.markdown("### 🔧 Code đã sửa (LLM đề xuất)")
                        st.code(patched_code, language=language.lower())

            # =================================================================
            #  COMPILER OK → GỬI API CHẤM BÀI
            # =================================================================
            else:
                st.success("**Cú pháp OK! Đang gửi API...**")
                with st.spinner("Chờ kết quả từ API..."):
                    data, err = submit_to_api(source_code, lang_id, stdin)

                if err:
                    st.error(f"**Lỗi API:** {err}")
                else:
                    stdout = data.get("stdout", "") or ""
                    expected_clean = expected_output.strip()
                    output_clean = stdout.strip()
                    is_correct = output_clean == expected_clean
                    verdict = "Accepted" if is_correct else "Wrong Answer"

                    st.markdown(f"### **{verdict}**")

                    col_a, col_b = st.columns(2)
                    with col_a:
                        st.markdown("**Output**")
                        st.code(stdout if stdout else "(rỗng)", language="text")
                    with col_b:
                        st.markdown("**Expected**")
                        st.code(expected_output, language="text")

                    st.caption(
                        f"⏱ {data.get('time', 'N/A')}s | "
                        f"{data.get('memory', 'N/A')} KB"
                    )

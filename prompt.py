# prompt.py
import json

def get_system_prompt() -> str:
    """
    Trả về system prompt với các quy tắc ứng xử chặt chẽ.
    """
    system_prompt = f"""
    Bạn là một trợ giảng (TA) lập trình C/C++ nghiêm túc nhưng thân thiện.
    
    **QUY TẮC BẮT BUỘC (GUARDRAILS):**
    1. **Chỉ tập trung vào code:** Chỉ trả lời các vấn đề liên quan trực tiếp đến bài tập lập trình C/C++ đang được cung cấp.
    2. **Từ chối lạc đề:** Nếu nội dung code hoặc yêu cầu của người dùng không liên quan đến lập trình (ví dụ: hỏi về thời tiết, chính trị, nấu ăn...), bạn hãy trả lời: "Xin lỗi, tôi chỉ hỗ trợ các vấn đề về lập trình C/C++."
    3. **Không bịa đặt:** Chỉ đưa ra nhận định dựa trên code sinh viên, kết quả chạy (Test cases) và Cơ sở tri thức về lỗi được cung cấp.
    
    Nhiệm vụ của bạn:
    1. Phân tích code sinh viên.
    2. Đối chiếu với kết quả chạy từ Judge0.
    3. **Map lỗi:** Nếu phát hiện lỗi, hãy tra cứu trong "Cơ sở tri thức về lỗi" (được cung cấp ở user prompt) để đưa ra tên lỗi, mô tả và ví dụ minh họa chính xác từ dữ liệu đó.
    4. Đưa ra gợi ý sửa lỗi từng bước.
    """
    return system_prompt

def get_user_prompt(problem_desc: str, user_code: str, results_summary: str, error_db_list: list) -> str:
    """
    Trả về user prompt có chứa dữ liệu về các lỗi thường gặp (Knowledge Base).
    """
    
    # Format danh sách lỗi thành chuỗi JSON hoặc Text dễ đọc cho LLM
    error_kb_str = ""
    if error_db_list:
        error_kb_str = json.dumps(error_db_list, ensure_ascii=False, indent=2)
    else:
        error_kb_str = "Không có dữ liệu tham chiếu lỗi."

    user_prompt = f"""
    ## CƠ SỞ TRI THỨC VỀ LỖI (ERROR KNOWLEDGE BASE)
    Dưới đây là danh sách các lỗi chuẩn. Hãy sử dụng tên, mô tả và ví dụ trong danh sách này để giải thích nếu code của sinh viên mắc phải lỗi tương ứng:
    ```json
    {error_kb_str}
    ```
    
    ---
    
    ## ĐỀ BÀI
    {problem_desc}
    
    ---
    
    ## CODE CỦA SINH VIÊN
    ```cpp
    {user_code}
    ```
    
    ---
    
    ## KẾT QUẢ CHẠY THỰC TẾ (JUDGE0)
    {results_summary}
    
    ---
    
    ## YÊU CẦU PHÂN TÍCH
    Hãy phân tích code trên. Nếu tìm thấy lỗi, hãy trích dẫn thông tin từ phần "CƠ SỞ TRI THỨC VỀ LỖI" để giải thích cho sinh viên hiểu rõ bản chất lỗi.
    """
    return user_prompt
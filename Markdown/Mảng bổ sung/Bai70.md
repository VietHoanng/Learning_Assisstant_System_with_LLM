# Topic

* **id**: T01
* **name**: Mảng

---

# Problem

* **id**: P70
* **name**: Bài 70
* **description** :
Viết chương trình thực hiện những yêu cầu sau:
1.  **Tạo ngẫu nhiên mảng một chiều** $n$ phần tử nguyên có giá trị chứa trong đoạn $[-100, 100]$ và **xuất mảng**.
2.  Hãy **chuyển các phần tử có trị lẻ về đầu mảng**, các phần tử có trị **chẵn về cuối mảng**. Các phần tử có trị **0 nằm ở giữa**.

---

## Ví dụ kết quả chạy chương trình

```
Nhap n: 10 Mang goc: 3 8 -5 12 7 0 15 4 1 10 Mang sau khi sap xep: 3 -5 7 15 1 0 12 4 8 10
*(Lưu ý: Thứ tự tương đối của các phần tử trong từng nhóm (Lẻ, 0, Chẵn) có thể được giữ nguyên hoặc không, tùy thuộc vào giải thuật phân hoạch được chọn).*
```

---

# Solution

*   **id** : S70
*   **explanation (Hướng dẫn cách giải từng bước)** :
    1.  **Tạo và Xuất mảng:** Nhập giá trị $n$. Sinh ngẫu nhiên mảng $n$ phần tử trong đoạn $[-100, 100]$ [1, 2].
    2.  **Phân hoạch mảng (Three-way Partitioning):**
        *   Đây là bài toán sắp xếp các phần tử thành ba nhóm: Lẻ (đầu), Chẵn (cuối), và 0 (ở giữa) [Conversation History].
        *   **Chiến lược:** Có thể sử dụng kỹ thuật phân hoạch hai bước hoặc thuật toán ba con trỏ (tương tự như Dutch National Flag Problem) [3].
        *   **Thực hiện 3 con trỏ (In-place):**
            *   Sử dụng ba con trỏ: `low` (theo dõi ranh giới Lẻ/Không Lẻ), `mid` (phần tử đang xét), và `high` (theo dõi ranh giới Chẵn/Không Chẵn).
            *   Duyệt mảng bằng `mid`.
            *   Nếu `a[mid]` là **số lẻ**: Đổi chỗ `a[mid]` với `a[low]`, tăng cả `low` và `mid`.
            *   Nếu `a[mid]` là **số chẵn** (và khác 0): Đổi chỗ `a[mid]` với `a[high]`, giảm `high`. (Không tăng `mid` vì phần tử mới đổi về `mid` cần được kiểm tra lại).
            *   Nếu `a[mid]` là **số 0**: Giữ nguyên vị trí và chỉ tăng `mid`.
        *   Kết quả cuối cùng là mảng được phân thành ba vùng liền kề: Lẻ | 0 | Chẵn.
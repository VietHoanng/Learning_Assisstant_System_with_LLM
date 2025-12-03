# Topic

* **id**: T01
* **name**: Mảng

---

# Problem

* **id**: P64
* **name**: Bài 64
* **description** :
Viết chương trình thực hiện những yêu cầu sau:
1.  **Tạo ngẫu nhiên mảng một chiều** $n$ phần tử nguyên có giá trị chứa trong đoạn $[-100, 100]$ và **xuất mảng**.
2.  **Đếm số phần tử** chia hết cho 4 và có chữ số tận cùng là 6.
3.  **Thay các phần tử lẻ** bằng 2 lần giá trị của nó.

---

## Ví dụ kết quả chạy chương trình

[Không có ví dụ kết quả chạy chương trình trực tiếp trong các nguồn được cung cấp]

---

# Solution

*   **id** : S64
*   **explanation (Hướng dẫn cách giải từng bước)** :
    1.  **Tạo và Xuất mảng:** Nhập giá trị $n$ (số phần tử của mảng). Sinh ngẫu nhiên mảng $n$ phần tử, với các giá trị nằm trong đoạn $[-100, 100]$ [1, 2] và xuất mảng ra màn hình.
    2.  **Đếm phần tử thỏa điều kiện:**
        *   Duyệt qua từng phần tử $a[i]$ của mảng.
        *   Để thỏa mãn yêu cầu, phần tử $a[i]$ phải đồng thời thỏa mãn hai điều kiện:
            *   **Chia hết cho 4:** $a[i] \pmod 4 = 0$.
            *   **Chữ số tận cùng là 6:** Giá trị tuyệt đối của phần tử đó phải có chữ số cuối là 6. Ta kiểm tra $\left| a[i] \right| \pmod{10} = 6$.
        *   Đếm số lượng các phần tử thỏa mãn cả hai điều kiện này.
    3.  **Thay thế phần tử lẻ:**
        *   Duyệt qua mảng.
        *   Đối với mỗi phần tử $a[i]$ nếu là số lẻ ($a[i] \pmod 2 \ne 0$), hãy gán lại giá trị của nó bằng 
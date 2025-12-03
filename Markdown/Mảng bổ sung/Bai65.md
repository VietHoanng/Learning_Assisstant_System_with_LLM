# Topic

* **id**: T01
* **name**: Mảng

---

# Problem

* **id**: P65
* **name**: Bài 65
* **description** :
Viết chương trình thực hiện những yêu cầu sau:
1.  **Tạo mảng một chiều** $n$ phần tử nguyên có giá trị **nhập vào từ bàn phím** [1].
2.  Tính **trung bình cộng của các số nguyên âm lẻ** có trong mảng [2].
3.  **Xóa các phần tử có trị trùng nhau** trong mảng, chỉ chừa lại một phần tử [2].

---

## Ví dụ kết quả chạy chương trình

```
Nhap n: 10 - Nhap 10 phan tu: 2 2 -3 7 4 -5 4 9 -1 -1  Trung binh cong nguyen am le = -2.50 2 -3 7 4 -5 9 -1
*(Lưu ý: Trung bình cộng của các số nguyên âm lẻ là $(-3 + -5 + -1 + -1) / 4 = -10 / 4 = -2.50$. Mảng sau khi xóa các giá trị trùng lặp sẽ chỉ còn các phần tử duy nhất xuất hiện lần đầu: 2 -3 7 4 -5 9 -1) [2].*
```

---

# Solution

*   **id** : S65
*   **explanation (Hướng dẫn cách giải từng bước)** :
    1.  **Tạo mảng:** Nhập giá trị $n$ (tối đa 99) và nhập lần lượt $n$ phần tử nguyên từ bàn phím [2].
    2.  **Tính Trung bình cộng số nguyên âm lẻ:**
        *   Duyệt mảng, kiểm tra từng phần tử $a[i]$: nếu $a[i] < 0$ (nguyên âm) và $a[i] \pmod 2 \ne 0$ (số lẻ).
        *   Sử dụng hai biến: một biến để **tính tổng** $S$ và một biến để **đếm** $C$ số lượng các phần tử thỏa mãn điều kiện [5].
        *   Để tính trung bình cộng, cần đảm bảo **phép chia là phép chia số thực** (ví dụ: ép kiểu `(float) S / C`) [5].
        *   Phải **xét trường hợp** $C = 0$ (không có phần tử nguyên âm lẻ nào) để tránh lỗi chia cho 0 [5].
    3.  **Xóa các phần tử trùng nhau:**
        *   Đây là thao tác giữ lại các phần tử duy nhất (unique elements).
        *   Một phương pháp là **sử dụng vòng lặp lồng nhau** để duyệt mảng [6]. Với mỗi phần tử $a[i]$, kiểm tra xem nó đã xuất hiện ở các vị trí trước đó ($a[j]$ với $j < i$) hay chưa. Nếu đã xuất hiện, ta bỏ qua nó; nếu chưa, ta giữ lại nó.
        *   Hoặc, ta có thể **sao chép các phần tử không trùng lặp** sang một mảng mới (hoặc viết đè lên các vị trí đầu mảng cũ) [7]. Trong quá trình sao chép, chỉ những phần tử xuất hiện lần đầu tiên mới được chuyển sang [6].
        *   Cuối cùng, cập nhật lại số phần tử $n$ của mảng.
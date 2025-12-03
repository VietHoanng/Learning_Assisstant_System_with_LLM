# Topic

* **id**: T01
* **name**: Mảng

---

# Problem

* **id**: P66
* **name**: Bài 66
* **description** :
Viết chương trình thực hiện những yêu cầu sau:
1.  **Tạo ngẫu nhiên mảng một chiều** $n$ phần tử nguyên có giá trị chứa trong đoạn $[-100, 100]$ và **xuất mảng** [1].
2.  Dùng **một vòng lặp**, tìm phần tử có trị **nhỏ nhất và lớn nhất** của mảng [1].
3.  **Xóa các phần tử** trong mảng có trị trùng với giá trị lớn nhất của mảng, **trừ phần tử tìm được đầu tiên** [2].

---

## Ví dụ kết quả chạy chương trình

```
Nhap n: 10  21 1 -68 24 22 -76 -69 0 24 -84 max = 24 min = -84 21 1 -68 24 22 -76 -69 0 -84
*(Lưu ý: Trong ví dụ trên, giá trị lớn nhất là 24 xuất hiện hai lần. Phần tử 24 đầu tiên được giữ lại, phần tử 24 thứ hai bị xóa) [2].*
```

---

# Solution

*   **id** : S66
*   **explanation (Hướng dẫn cách giải từng bước)** :
    1.  **Tạo và Xuất mảng:** Nhập giá trị $n$. Sinh ngẫu nhiên mảng $n$ phần tử trong đoạn $[-100, 100]$ [1].
    2.  **Tìm Max/Min (Một vòng lặp):**
        *   Giả định phần tử đầu tiên (chỉ số 0) là phần tử lớn nhất (`maxpos = 0`) và nhỏ nhất (`minpos = 0`) [5, 6].
        *   Duyệt mảng từ phần tử thứ hai (chỉ số 1) trở đi. Trong một vòng lặp, thực hiện hai phép so sánh trong mỗi bước lặp [6].
        *   Nếu phần tử đang xét lớn hơn `a[maxpos]`, cập nhật `maxpos` [6].
        *   Nếu phần tử đang xét nhỏ hơn `a[minpos]`, cập nhật `minpos`.
        *   Xuất ra `a[maxpos]` và `a[minpos]`.
    3.  **Xóa phần tử trùng với Max (trừ lần đầu):**
        *   Duyệt mảng từ đầu. Khi gặp một phần tử có giá trị bằng `a[maxpos]`, cần kiểm tra xem phần tử đó có phải là phần tử đầu tiên được tìm thấy (tại `maxpos`) hay không [2].
        *   Vì yêu cầu là **chỉ giữ lại phần tử tìm thấy đầu tiên** [2], ta cần xóa tất cả các phần tử khác có giá trị trùng với giá trị lớn nhất.
        *   Áp dụng kỹ thuật xóa phần tử: dịch chuyển dồn từng phần tử của mảng sau vị trí cần xóa chồng lên phần tử ngay trước nó [7]. Cần nhớ **giảm số phần tử** $n$ sau khi xóa và điều chỉnh con trỏ vòng lặp để tránh bỏ sót phần tử dồn lên. Hoặc có thể dùng phương pháp sao chép các phần tử không cần xóa sang các vị trí đầu mảng cũ (ghi đè) [8].
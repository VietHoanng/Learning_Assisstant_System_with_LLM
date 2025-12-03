# Topic

* **id**: T01
* **name**: Mảng

---

# Problem

* **id**: P71
* **name**: Bài 71
* **description** :
Viết chương trình thực hiện những yêu cầu sau:
1.  **Tạo mảng một chiều** $n$ phần tử nguyên có giá trị **nhập vào từ bàn phím**.
2.  **Kiểm tra xem mảng có đối xứng hay không**.
3.  Hãy **dịch trái xoay vòng mảng $k$ lần**, $k$ nhập từ bàn phím.

---

## Ví dụ kết quả chạy chương trình

```
Nhap n: 10 
- Nhap 10 phan tu: 1 2 3 4 5 5 4 3 2 1 
- Doi xung
- Nhap so lan can dich: 3 
4 5 5 4 3 2 1 1 2 3
*(Thông tin ví dụ kết quả chạy chương trình này được tổng hợp từ nguồn [1].)*
```

---

# Solution

*   **id** : S71
*   **explanation (Hướng dẫn cách giải từng bước)** :
    1.  **Tạo mảng:** Nhập giá trị $n$ (số phần tử, tối đa 99 [1]). Nhập lần lượt $n$ phần tử nguyên từ bàn phím [1].
    2.  **Kiểm tra tính đối xứng:**
        *   Một mảng được coi là **đối xứng** nếu nó đọc giống nhau từ trái sang phải và từ phải sang trái.
        *   Dùng một vòng lặp duyệt từ đầu mảng ($a$) đến vị trí giữa mảng (ví dụ: $i < n/2$).
        *   Trong mỗi lần lặp, so sánh phần tử hiện tại $a[i]$ với phần tử đối xứng ở cuối mảng $a[n - 1 - i]$ [1].
        *   Nếu tất cả các cặp đều bằng nhau, mảng là đối xứng. Nếu tìm thấy bất kỳ cặp nào khác nhau, kết luận mảng không đối xứng và dừng kiểm tra.
    3.  **Dịch trái xoay vòng $k$ lần:**
        *   **Dịch trái xoay vòng** (Left Cyclic Shift) nghĩa là phần tử đầu tiên sau khi dịch sẽ chuyển về cuối mảng.
        *   Cần nhập số lần dịch $k$ từ bàn phím [1].
        *   Thao tác này có thể được thực hiện bằng cách lặp lại thao tác **dịch trái 1 vị trí** $k$ lần.
        *   **Kỹ thuật dịch trái 1 vị trí:** Lưu phần tử đầu tiên ($a$) vào một biến tạm, sau đó dồn tất cả các phần tử còn lại lên một vị trí về bên trái ($a[i] = a[i+1]$), cuối cùng gán phần tử tạm vào vị trí cuối cùng ($a[n-1]$).
# Topic

* **id**: T01
* **name**: Mảng

---

# Problem

* **id**: P61
* **name**: Bài 61
* **description** :
Viết chương trình thực hiện những yêu cầu sau:
1.  **Tạo mảng một chiều** $n$ phần tử nguyên có giá trị **nhập vào từ bàn phím**.
2.  Hãy **đếm số các phần tử có trị là lũy thừa của 2** có trong mảng.
3.  Nhập $x$ nguyên, **xóa các phần tử** trong mảng có trị trùng với $x$.

---

## Ví dụ kết quả chạy chương trình

```
Nhap n: 10 Nhap 10 phan tu: 2 -5 4 7 9 -8 32 16 11 4 Co 5 so la luy thua cua 2 Nhap x: 4 2 -5 7 9 -8 32 16 11
*(Lưu ý: Ví dụ cho thấy giá trị '4' được nhập để xóa, và sau đó 2 phần tử có giá trị 4 đã bị xóa, còn lại 8 
```

---

# Solution

*   **id** : S61
*   **explanation (Hướng dẫn cách giải từng bước)** :
    1.  **Tạo mảng:** Nhập giá trị $n$ (tối đa 99) và nhập lần lượt $n$ phần tử nguyên từ bàn phím [3].
    2.  **Đếm lũy thừa của 2:**
        *   **Định nghĩa:** Một số được coi là lũy thừa của 2 nếu số đó **có bit 1 duy nhất** là bit MSB (Most Significant Bit) [3].
        *   Cần xây dựng một hàm hoặc macro để kiểm tra tính chất này, thường liên quan đến các toán tử thao tác bit (bitwise operators) [3].
        *   Duyệt qua các phần tử của mảng và đếm số lượng các phần tử thỏa mãn điều kiện là lũy thừa của 2.
    3.  **Xóa phần tử trùng trị $x$:**
        *   Nhập giá trị $x$ cần xóa [3].
        *   Thao tác xóa các phần tử có trị trùng với $x$ có thể được thực hiện bằng cách sao chép các phần tử có trị **khác $x$** sang một mảng phụ khác [4].
        *   Nếu không dùng mảng phụ, khi xóa một phần tử (bằng cách dịch trái dồn các phần tử phía sau lên), cần chú ý lùi con trỏ duyệt mảng (`i--` trong vòng lặp `for`) để đảm bảo ký tự phía sau vừa được dồn lên không bị bỏ qua trong lần duyệt kế tiếp [5].
        *   Cập nhật lại số phần tử $n$ của mảng sau khi xóa [3].
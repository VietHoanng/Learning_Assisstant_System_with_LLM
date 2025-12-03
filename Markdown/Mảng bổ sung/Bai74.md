# Topic

* **id**: T01
* **name**: Mảng

---

# Problem

* **id**: P74
* **name**: Bài 74
* **description** :
Viết chương trình thực hiện những yêu cầu sau:
1.  **Tạo mảng một chiều** $n$ phần tử nguyên có giá trị **nhập vào từ bàn phím** [1].
2.  **Thống kê số lần xuất hiện** của các phần tử trong mảng [1].

---

## Ví dụ kết quả chạy chương trình

```
Nhap n: 10 
Nhap 10 phan tu: 1 2 2 3 4 3 2 5 5 3
Doi xung Nhap so lan can dich: 3 
1[1] 2[3] 3[3] 4[1] 5[2]
*(Thông tin ví dụ kết quả chạy chương trình này được trích từ nguồn, bao gồm cả giới hạn nhập n [2, 3] [1].)*
```

---

# Solution

*   **id** : S74
*   **explanation (Hướng dẫn cách giải từng bước)** :
    1.  **Tạo mảng:** Nhập giá trị $n$ và nhập lần lượt $n$ phần tử nguyên từ bàn phím [1].
    2.  **Thống kê tần suất xuất hiện:**
        *   Vấn đề chủ yếu của bài tập này là chỉ đếm số lần xuất hiện của một phần tử **nếu nó xuất hiện lần đầu tiên** trong mảng [6].
        *   **Kỹ thuật:** Sử dụng vòng lặp lồng nhau [6].
        *   **Vòng lặp ngoài** duyệt qua từng phần tử $a[i]$ của mảng.
        *   **Bước kiểm tra duy nhất (Unique Check):** Trước khi đếm tần suất cho $a[i]$, cần kiểm tra xem phần tử này đã được thống kê ở các vị trí trước đó (chỉ số $j < i$) hay chưa. Nếu đã xuất hiện, ta bỏ qua [6].
        *   **Vòng lặp trong** (chỉ chạy nếu phần tử là duy nhất tính đến vị trí $i$): Duyệt phần còn lại của mảng để **đếm (count)** tất cả các phần tử trùng với $a[i]$ [6].
        *   Xuất kết quả thống kê theo định dạng: `giá trị[tần suất]` [1].

*(Lưu ý: Phương pháp đếm này thường được gọi là "duyệt và đếm" (Traverse and Count) và cần kiểm soát chặt chẽ để tránh tính tần suất của các ký tự đã xuất hiện, đặc điểm này được đề cập khi so sánh với Bài 75 [6, 7].)*
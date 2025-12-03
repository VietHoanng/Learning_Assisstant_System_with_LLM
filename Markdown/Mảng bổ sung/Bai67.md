# Topic

* **id**: T01
* **name**: Mảng

---

# Problem

* **id**: P67
* **name**: Bài 67
* **description** :
Viết chương trình thực hiện những yêu cầu sau:
1.  **Tạo ngẫu nhiên mảng một chiều** $n$ phần tử nguyên có giá trị chứa trong đoạn $[-100, 100]$ và **xuất mảng** [1].
2.  **Sắp xếp** sao cho **các vị trí chứa trị chẵn** trên mảng vẫn **chứa trị chẵn** nhưng có **thứ tự tăng**, các **vị trí chứa trị lẻ** trên mảng vẫn **chứa trị lẻ** nhưng có **thứ tự giảm** [1].

---

## Ví dụ kết quả chạy chương trình

```
Nhap n: 10  Mang goc: 3 8 -5 12 7 -2 15 4 1 10 Mang sau khi sap xep: 15 -2 7 4 3 8 1 10 -5 12
*(Giải thích ví dụ: Các giá trị chẵn ban đầu (8, 12, -2, 4, 10) được sắp tăng thành (-2, 4, 8, 10, 12) và giữ nguyên các vị trí chứa số chẵn. Các giá trị lẻ ban đầu (3, -5, 7, 15, 1) được sắp giảm thành (15, 7, 3, 1, -5) và giữ nguyên các vị trí chứa số lẻ.)*
```

---

# Solution

*   **id** : S67
*   **explanation (Hướng dẫn cách giải từng bước)** :
    1.  **Tạo và Xuất mảng:** Nhập giá trị $n$. Sinh ngẫu nhiên mảng $n$ phần tử trong đoạn $[-100, 100]$ [1].
    2.  **Sắp xếp có điều kiện (Conditional Partitioned Sort):**
        *   **Bước A - Tách phần tử:** Cần duyệt mảng gốc và lưu trữ riêng biệt (sử dụng hai mảng phụ hoặc hai cấu trúc dữ liệu tạm thời) hai nhóm phần tử:
            *   Tập hợp các **vị trí và giá trị chẵn** (ví dụ: Index/Value).
            *   Tập hợp các **vị trí và giá trị lẻ** (ví dụ: Index/Value).
        *   **Bước B - Sắp xếp giá trị:**
            *   Sắp xếp các giá trị chẵn theo **thứ tự tăng dần** [1].
            *   Sắp xếp các giá trị lẻ theo **thứ tự giảm dần** [1].
        *   **Bước C - Ghi đè trở lại:**
            *   Duyệt qua danh sách các vị trí chứa số chẵn đã lưu ở Bước A, và lần lượt điền các giá trị chẵn đã sắp xếp (từ Bước B) vào các vị trí đó.
            *   Tương tự, duyệt qua danh sách các vị trí chứa số lẻ đã lưu ở Bước A, và lần lượt điền các giá trị lẻ đã sắp xếp (từ Bước B) vào các vị trí đó.

(Bài tập này có thể được giải bằng cách sử dụng hai mảng phụ để lưu trữ riêng các trị chẵn và trị lẻ, sau đó sử dụng các thuật toán sắp xếp chuẩn để sắp xếp hai mảng này, và cuối cùng duyệt lại mảng gốc để ghi các giá trị đã sắp xếp vào đúng vị trí của chúng.)
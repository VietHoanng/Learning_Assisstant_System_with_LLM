// --- XỬ LÝ TOPIC: THUẬT TOÁN SẮP XẾP (T04) ---

// 2. Tạo Node Topic
MERGE (t:Topic {id: 'T04'})
SET t.name = 'Thuật toán sắp xếp';

// --- XỬ LÝ BÀI TẬP 78b (Sắp xếp cơ bản) ---

// 3. Tạo Node Problem: Bài 78b
MERGE (p78b:Problem {id: 'P78b'})
SET p78b.name = 'Bài 78b: Sắp xếp cơ bản trên mảng',
    p78b.description = 'Viết chương trình thực hiện các yêu cầu sau:\n1. Tạo ngẫu nhiên mảng một chiều n phần tử nguyên [-100, 100] và xuất mảng.\n2. Sắp xếp các phần tử trong mảng theo thứ tự tăng dần.\n3. Xuất mảng sau khi sắp xếp.\n\nLưu ý thuật toán: Sử dụng Sắp xếp chọn (Selection Sort) hoặc Đổi chỗ trực tiếp (Interchange Sort) với 2 vòng lặp lồng nhau.',
    p78b.example = 'Nhap n: 10\n-94 63 -78 2 7 -26 -82 8 -18 39\nMang sap xep tang: -94 -82 -78 -26 -18 2 7 8 39 63';

// 4. Tạo Node Solution: Lời giải Bài 78b
MERGE (s78b:Solution {id: 'S78b'})
SET s78b.explanation = '1. Khởi tạo và Nhập liệu: Nhập n, dùng srand(time(NULL)) để sinh mảng ngẫu nhiên trong đoạn [-100, 100].\n2. Thực hiện Sắp xếp (Tăng dần): Dùng 2 vòng lặp.\n   - Vòng ngoài (i): 0 -> n-2.\n   - Vòng trong (j): i+1 -> n-1.\n   - So sánh: Nếu a[i] > a[j] thì Hoán vị (Swap).\n3. Kết thúc: Xuất mảng đã sắp xếp.';

// --- XỬ LÝ BÀI TẬP 67b (Sắp xếp nâng cao) ---

// 5. Tạo Node Problem: Bài 67b
MERGE (p67b:Problem {id: 'P67b'})
SET p67b.name = 'Bài 67b: Sắp xếp nâng cao (Áp dụng cho cấu trúc dữ liệu)',
    p67b.description = 'Viết chương trình sắp xếp mảng theo quy tắc đặc biệt:\n1. Các vị trí ban đầu chứa số CHẴN: Sắp xếp TĂNG dần (nhưng vẫn nằm ở vị trí chẵn).\n2. Các vị trí ban đầu chứa số LẺ: Sắp xếp GIẢM dần (nhưng vẫn nằm ở vị trí lẻ).\n\nQuy tắc hoán chuyển:\n- Nếu cả 2 số chẵn và a[i] > a[j] -> Swap.\n- Nếu cả 2 số lẻ và a[i] < a[j] -> Swap.\n- Nếu khác tính chẵn lẻ -> Giữ nguyên.',
    p67b.example = 'Nhap n: 10\n72 -8 45 -97 77 25 -86 86 -2 60\nMang sap xep tang: -86 -8 77 45 25 -97 -2 60 72 86\n(Chẵn tăng dần, Lẻ giảm dần)';

// 6. Tạo Node Solution: Lời giải Bài 67b
MERGE (s67b:Solution {id: 'S67b'})
SET s67b.explanation = '1. Khởi tạo: Nhập n, sinh mảng ngẫu nhiên.\n2. Xử lý sắp xếp (Dùng 2 vòng lặp i, j):\n   - Kiểm tra điều kiện phức hợp:\n   - Nếu a[i], a[j] cùng Chẵn: Swap nếu a[i] > a[j].\n   - Nếu a[i], a[j] cùng Lẻ: Swap nếu a[i] < a[j].\n   - Các trường hợp còn lại: Bỏ qua.\n3. Xuất kết quả: In mảng sau khi xử lý.';


// Chạy sau để tạo mối quan hệ
// Đoạn lệnh riêng biệt để tạo quan hệ (chạy sau khi đã tạo Node)

// 1. Tìm lại Node Topic (Thuật toán sắp xếp)
MATCH (t:Topic {id: 'T04'})

// 2. Tìm lại Node Problem và Solution của Bài 78b
MATCH (p78b:Problem {id: 'P78b'})
MATCH (s78b:Solution {id: 'S78b'})

// 3. Tìm lại Node Problem và Solution của Bài 67b
MATCH (p67b:Problem {id: 'P67b'})
MATCH (s67b:Solution {id: 'S67b'})

// 4. Thực hiện nối dây (Create Relationships)

// Nối Topic -> Problems
MERGE (t)-[:HAS_PROBLEM]->(p78b)
MERGE (t)-[:HAS_PROBLEM]->(p67b)

// Nối Problem -> Solutions
MERGE (p78b)-[:HAS_SOLUTION]->(s78b)
MERGE (p67b)-[:HAS_SOLUTION]->(s67b);
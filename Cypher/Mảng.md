
// --- BẮT ĐẦU KHỐI TẠO DỮ LIỆU ---

// 2. Tạo hoặc Tìm Node Topic
MERGE (t:Topic {id: 'T01'})
SET t.name = 'Mảng';

// 3. Tạo hoặc Tìm Node Problem: Bài 62
MERGE (p1:Problem {id: 'P62'})
SET p1.name = 'Bài 62',
    p1.description = 'Viết chương trình thực hiện những yêu cầu sau:\n1. Tạo ngẫu nhiên mảng một chiều gồm n phần tử nguyên [-100, 100].\n2. Tính tổng các số nguyên dương.\n3. Xóa phần tử có chỉ số p.',
    p1.example = 'Nhap n: 10...';

// 4. Tạo hoặc Tìm Node Solution: Lời giải Bài 62
MERGE (s1:Solution {id: 'S62'})
SET s1.explanation = '1. Nhập giá trị n.\n2. Sinh mảng ngẫu nhiên.\n3. Xuất mảng.\n4. Tính tổng dương.\n5. Nhập p và xóa phần tử.';

// 5. Tạo hoặc Tìm Node Problem: Bài 63
MERGE (p2:Problem {id: 'P63'})
SET p2.name = 'Bài 63',
    p2.description = 'Viết chương trình:\n1. Tạo mảng [10, 20].\n2. Kiểm tra tổng chẵn/lẻ theo vị trí.\n3. Tìm cặp nguyên tố cùng nhau.',
    p2.example = 'Nhap n [4, 5]: 5...';

// 6. Tạo hoặc Tìm Node Solution: Lời giải Bài 63
MERGE (s2:Solution {id: 'S63'})
SET s2.explanation = '1. Hàm GCD.\n2. Nhập N.\n3. Tạo và Xuất mảng.\n4. Tính tổng đặc biệt.\n5. Tìm cặp nguyên tố cùng nhau.';

// Chạy sau để tạo mối quan hệ
// Đoạn lệnh riêng biệt để tạo quan hệ (chạy sau khi đã tạo Node)
MATCH (t:Topic {id: 'T01'})
MATCH (p1:Problem {id: 'P62'})
MATCH (s1:Solution {id: 'S62'})
MATCH (p2:Problem {id: 'P63'})
MATCH (s2:Solution {id: 'S63'})

MERGE (t)-[:HAS_PROBLEM]->(p1)
MERGE (p1)-[:HAS_SOLUTION]->(s1)
MERGE (t)-[:HAS_PROBLEM]->(p2)
MERGE (p2)-[:HAS_SOLUTION]->(s2);
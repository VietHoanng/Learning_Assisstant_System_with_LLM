// --- XỬ LÝ TOPIC: ĐỆ QUY (T03) ---

// 2. Tạo Node Topic
MERGE (t:Topic {id: 'T03'})
SET t.name = 'Đệ quy';

// --- XỬ LÝ BÀI TẬP 155 (Fibonacci) ---

// 3. Tạo Node Problem: Bài 155
MERGE (p155:Problem {id: 'P155'})
SET p155.name = 'Bài 155: Tính toán theo công thức truy hồi',
    p155.description = 'Viết hàm đệ quy F(n) tính số Fibonacci thứ n (n nguyên, 0 < n < 40, nhập từ bàn phím) theo công thức truy hồi:\nF_n = 1 (nếu n=1, 2); F_n = F(n-1) + F(n-2) (nếu n>2).\n\nLưu ý:\n* Trường hợp cơ sở: n=1 hoặc n=2, trả về 1.\n* Trường hợp tổng quát: Gọi đệ quy nhị phân với n-1 và n-2.',
    p155.example = 'Nhap n (0 < n < 40): 24\nDe quy : Fi(24) = 46368';

// 4. Tạo Node Solution: Lời giải Bài 155
MERGE (s155:Solution {id: 'S155'})
SET s155.explanation = '1. Thiết kế hàm đệ quy F(n) trả về kiểu long/long long.\n2. Cài đặt điều kiện dừng (Base Case): Nếu n == 1 hoặc n == 2, return 1.\n3. Cài đặt bước đệ quy (Recursive Step): return F(n-1) + F(n-2).\n4. Hàm main: Nhập n, kiểm tra điều kiện 0 < n < 40 và gọi hàm in kết quả.';

// --- XỬ LÝ BÀI TẬP 145 (Chuyển đổi cơ số) ---

// 5. Tạo Node Problem: Bài 145
MERGE (p145:Problem {id: 'P145'})
SET p145.name = 'Bài Tập 145: Đệ quy thay thế vòng lặp',
    p145.description = 'Viết các hàm đệ quy để chuyển đổi hệ cơ số:\n1. void ToBin(int n): Xuất dạng nhị phân.\n2. void ToHex(int n): Xuất dạng thập lục phân.\n\nLưu ý kỹ thuật:\nSử dụng Đệ quy đầu (Head Recursion): Lời gọi hàm đệ quy thực hiện TRƯỚC lệnh in để tận dụng Call Stack, giúp in ra kết quả đảo ngược (đúng thứ tự mong muốn).',
    p145.example = 'Nhập x: 123\nBin: 1111011\nHex: 7B';

// 6. Tạo Node Solution: Lời giải Bài 145
MERGE (s145:Solution {id: 'S145'})
SET s145.explanation = '1. Logic: Chia liên tục cho cơ số (2 hoặc 16), lấy số dư.\n2. Hàm ToBin(n):\n   - Base case: Nếu n = 0, kết thúc.\n   - Head Recursion: Gọi ToBin(n / 2) trước.\n   - In số dư n % 2 sau khi đệ quy trả về.\n3. Hàm ToHex(n):\n   - Tương tự, chia cho 16.\n   - Xử lý hiển thị: Nếu số dư >= 10 thì chuyển thành ký tự A-F.\n4. Hàm Main: Nhập n và gọi hai hàm chuyển đổi.';


// Chạy sau để tạo mối quan hệ
// Đoạn lệnh riêng biệt để tạo quan hệ (chạy sau khi đã tạo Node)

// 1. Tìm lại Node Topic (Đệ quy)
MATCH (t:Topic {id: 'T03'})

// 2. Tìm lại Node Problem và Solution của Bài 155
MATCH (p155:Problem {id: 'P155'})
MATCH (s155:Solution {id: 'S155'})

// 3. Tìm lại Node Problem và Solution của Bài 145
MATCH (p145:Problem {id: 'P145'})
MATCH (s145:Solution {id: 'S145'})

// 4. Thực hiện nối dây (Create Relationships)

// Nối Topic -> Problems
MERGE (t)-[:HAS_PROBLEM]->(p155)
MERGE (t)-[:HAS_PROBLEM]->(p145)

// Nối Problem -> Solutions
MERGE (p155)-[:HAS_SOLUTION]->(s155)
MERGE (p145)-[:HAS_SOLUTION]->(s145);
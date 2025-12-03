// --- XỬ LÝ TOPIC: VÒNG LẶP (T02) ---

// 2. Tạo Node Topic
MERGE (t:Topic {id: 'T02'})
SET t.name = 'Vòng lặp';

// --- XỬ LÝ BÀI TẬP 241 ---

// 3. Tạo Node Problem: Bài 241
MERGE (p241:Problem {id: 'P241'})
SET p241.name = 'Bài tập 241',
    p241.description = 'Nhập vào một số tự nhiên n (khai báo kiểu unsigned long). Thực hiện các yêu cầu sau:\n1. Đếm số chữ số: Xác định số tự nhiên n có bao nhiêu chữ số.\n2. Chữ số cuối cùng: Hãy tìm chữ số cuối cùng của n.\n3. Chữ số đầu tiên: Hãy tìm chữ số đầu tiên của n.\n4. Tổng các chữ số: Tính tổng các chữ số của n.\n5. Số đảo ngược: Hãy tìm số đảo ngược của n.\n\nLưu ý: Sử dụng vòng lặp (while hoặc do-while) kết hợp với các toán tử chia lấy dư (% 10) và chia lấy nguyên (/= 10).',
    p241.example = 'Nhập n: 43210 43210 co 5 chu so \nChu so cuoi cung la: 0 \nChu so dau tien la: 4 \nTong cac chu so la: 10 \nSo dao nguoc la: 1234';

// 4. Tạo Node Solution: Lời giải Bài 241
MERGE (s241:Solution {id: 'S241'})
SET s241.explanation = '1. Khai báo biến n kiểu unsigned long và các biến phụ: dem, tong, soDao, chuSoDau, temp.\n2. Nhập giá trị n từ bàn phím.\n3. Tìm Chữ số cuối cùng bằng cách lấy n % 10 ngay từ đầu.\n4. Gán temp = n. Sử dụng vòng lặp while (temp > 0) để xử lý từng chữ số:\n   * Lấy chữ số hàng đơn vị: dv = temp % 10.\n   * Tăng biến đếm số lượng chữ số.\n   * Cộng dv vào biến tổng.\n   * Tính số đảo ngược: soDao = soDao * 10 + dv.\n   * Gán chuSoDau = dv.\n   * Loại bỏ chữ số cuối cùng của temp: temp /= 10.\n5. Xử lý trường hợp đặc biệt: Nếu n = 0, gán số chữ số là 1, tổng là 0.\n6. Xuất lần lượt các kết quả.';

// --- XỬ LÝ BÀI TẬP 31 ---

// 5. Tạo Node Problem: Bài 31
MERGE (p31:Problem {id: 'P31'})
SET p31.name = 'Bài tập 31',
    p31.description = 'Viết chương trình in bảng cửu chương từ 2 đến 9 ra màn hình.\n\nYêu cầu đặc biệt về định dạng: Bảng cửu chương cần được trình bày theo dạng cột ngang. Tức là, hàng đầu tiên sẽ in phép nhân x1 của tất cả các bảng, hàng thứ hai in phép nhân x2...\n\nGợi ý thuật toán: Sử dụng vòng lặp lồng nhau (i chạy từ 1-10, j chạy từ 2-9).',
    p31.example = 'Bang cuu chuong \n|2x 1= 2|3x 1= 3|4x 1= 4|...|9x 1= 9| |2x 2= 4|3x 2= 6|4x 2= 8|...|9x 2=18| ... |2x10=20|3x10=30|4x10=40|...|9x10=90|';

// 6. Tạo Node Solution: Lời giải Bài 31
MERGE (s31:Solution {id: 'S31'})
SET s31.explanation = '1. Khai báo hai biến đếm i và j.\n2. In tiêu đề "Bang cuu chuong".\n3. Bắt đầu vòng lặp ngoài với i chạy từ 1 đến 10 (số dòng).\n4. Bắt đầu vòng lặp trong với j chạy từ 2 đến 9 (các cột).\n   * Tính tích ketQua = j * i.\n   * In ra màn hình theo định dạng: | j x i = ketQua |.\n5. Sau khi kết thúc vòng lặp trong, thực hiện lệnh xuống dòng.\n6. Vòng lặp ngoài tiếp tục tăng i lên 1.';


// Chạy sau để tạo mối quan hệ
// Đoạn lệnh riêng biệt để tạo quan hệ (chạy sau khi đã tạo Node)

// 1. Tìm lại Node Topic (Vòng lặp)
MATCH (t:Topic {id: 'T02'})

// 2. Tìm lại Node Problem và Solution của Bài 241
MATCH (p241:Problem {id: 'P241'})
MATCH (s241:Solution {id: 'S241'})

// 3. Tìm lại Node Problem và Solution của Bài 31
MATCH (p31:Problem {id: 'P31'})
MATCH (s31:Solution {id: 'S31'})

// 4. Thực hiện nối dây (Create Relationships)

// Nối Topic -> Problems
MERGE (t)-[:HAS_PROBLEM]->(p241)
MERGE (t)-[:HAS_PROBLEM]->(p31)

// Nối Problem -> Solutions
MERGE (p241)-[:HAS_SOLUTION]->(s241)
MERGE (p31)-[:HAS_SOLUTION]->(s31);
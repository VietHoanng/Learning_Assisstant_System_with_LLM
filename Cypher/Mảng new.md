
// --- TẠO NODE PROBLEM & SOLUTION CHO BÀI 61 ---
MERGE (p61:Problem {id: 'P61'})
SET p61.name = 'Bài 61',
    p61.description = 'Viết chương trình thực hiện những yêu cầu sau:\n1. Tạo mảng một chiều n phần tử nguyên có giá trị nhập vào từ bàn phím.\n2. Hãy đếm số các phần tử có trị là lũy thừa của 2 có trong mảng.\n3. Nhập x nguyên, xóa các phần tử trong mảng có trị trùng với x.',
    p61.example = 'Nhap n: 10 Nhap 10 phan tu: 2 -5 4 7 9 -8 32 16 11 4 Co 5 so la luy thua cua 2 Nhap x: 4 2 -5 7 9 -8 32 16 11';

MERGE (s61:Solution {id: 'S61'})
SET s61.explanation = '1. Tạo mảng: Nhập giá trị n (tối đa 99) và nhập lần lượt n phần tử nguyên từ bàn phím.\n2. Đếm lũy thừa của 2: Một số là lũy thừa của 2 nếu số đó có bit 1 duy nhất (dùng toán tử bitwise). Duyệt và đếm.\n3. Xóa phần tử trùng trị x: Nhập x. Thao tác xóa bằng cách sao chép sang mảng phụ HOẶC dịch trái dồn phần tử (cần chú ý lùi con trỏ duyệt i--). Cập nhật lại số phần tử n.';

// --- TẠO NODE PROBLEM & SOLUTION CHO BÀI 64 ---
MERGE (p64:Problem {id: 'P64'})
SET p64.name = 'Bài 64',
    p64.description = 'Viết chương trình thực hiện những yêu cầu sau:\n1. Tạo ngẫu nhiên mảng một chiều n phần tử nguyên có giá trị chứa trong đoạn [-100, 100] và xuất mảng.\n2. Đếm số phần tử chia hết cho 4 và có chữ số tận cùng là 6.\n3. Thay các phần tử lẻ bằng 2 lần giá trị của nó.',
    p64.example = NULL; // Không có ví dụ cụ thể

MERGE (s64:Solution {id: 'S64'})
SET s64.explanation = '1. Tạo và Xuất mảng: Nhập n. Sinh ngẫu nhiên n phần tử trong [-100, 100] và xuất.\n2. Đếm phần tử thỏa điều kiện: Duyệt mảng. Điều kiện là: (a[i] % 4 = 0) VÀ (|a[i]| % 10 = 6).\n3. Thay thế phần tử lẻ: Duyệt mảng. Nếu a[i] là số lẻ (a[i] % 2 != 0), gán lại giá trị mới = a[i] * 2.';

// --- TẠO NODE PROBLEM & SOLUTION CHO BÀI 65 ---
MERGE (p65:Problem {id: 'P65'})
SET p65.name = 'Bài 65',
    p65.description = 'Viết chương trình thực hiện những yêu cầu sau:\n1. Tạo mảng một chiều n phần tử nguyên có giá trị nhập vào từ bàn phím.\n2. Tính trung bình cộng của các số nguyên âm lẻ có trong mảng.\n3. Xóa các phần tử có trị trùng nhau trong mảng, chỉ chừa lại một phần tử.',
    p65.example = 'Nhap n: 10 - Nhap 10 phan tu: 2 2 -3 7 4 -5 4 9 -1 -1  Trung binh cong nguyen am le = -2.50 2 -3 7 4 -5 9 -1';

MERGE (s65:Solution {id: 'S65'})
SET s65.explanation = '1. Tạo mảng: Nhập n và n phần tử.\n2. Tính TBC số nguyên âm lẻ: Duyệt mảng, kiểm tra (a[i] < 0) VÀ (a[i] % 2 != 0). Dùng biến S (tổng) và C (đếm). Phải dùng phép chia số thực và xét trường hợp C = 0.\n3. Xóa các phần tử trùng nhau (Giữ lại duy nhất): Dùng vòng lặp lồng nhau hoặc sao chép. Chỉ giữ lại phần tử xuất hiện lần đầu. Cập nhật lại số phần tử n.';

// --- TẠO NODE PROBLEM & SOLUTION CHO BÀI 67 ---
MERGE (p67:Problem {id: 'P67'})
SET p67.name = 'Bài 67',
    p67.description = 'Viết chương trình thực hiện những yêu cầu sau:\n1. Tạo ngẫu nhiên mảng một chiều n phần tử nguyên có giá trị chứa trong đoạn [-100, 100] và xuất mảng.\n2. Sắp xếp sao cho các vị trí chứa trị chẵn trên mảng vẫn chứa trị chẵn nhưng có thứ tự tăng, các vị trí chứa trị lẻ trên mảng vẫn chứa trị lẻ nhưng có thứ tự giảm.',
    p67.example = 'Nhap n: 10  Mang goc: 3 8 -5 12 7 -2 15 4 1 10 Mang sau khi sap xep: 15 -2 7 4 3 8 1 10 -5 12';

MERGE (s67:Solution {id: 'S67'})
SET s67.explanation = '1. Tạo và Xuất mảng: Nhập n, sinh ngẫu nhiên trong [-100, 100].\n2. Sắp xếp có điều kiện (Conditional Partitioned Sort):\n   - Bước A - Tách phần tử: Lưu trữ riêng biệt vị trí/giá trị chẵn và lẻ.\n   - Bước B - Sắp xếp giá trị: Chẵn tăng dần, Lẻ giảm dần.\n   - Bước C - Ghi đè trở lại: Điền các giá trị đã sắp xếp vào đúng vị trí ban đầu của chúng.';

// --- TẠO NODE PROBLEM & SOLUTION CHO BÀI 71 ---
MERGE (p71:Problem {id: 'P71'})
SET p71.name = 'Bài 71',
    p71.description = 'Viết chương trình thực hiện những yêu cầu sau:\n1. Tạo mảng một chiều n phần tử nguyên có giá trị nhập vào từ bàn phím.\n2. Kiểm tra xem mảng có đối xứng hay không.\n3. Hãy dịch trái xoay vòng mảng k lần, k nhập từ bàn phím.',
    p71.example = 'Nhap n: 10 \n- Nhap 10 phan tu: 1 2 3 4 5 5 4 3 2 1 \n- Doi xung\n- Nhap so lan can dich: 3 \n4 5 5 4 3 2 1 1 2 3';

MERGE (s71:Solution {id: 'S71'})
SET s71.explanation = '1. Tạo mảng: Nhập n và n phần tử.\n2. Kiểm tra tính đối xứng: Dùng vòng lặp i < n/2, so sánh a[i] với a[n - 1 - i].\n3. Dịch trái xoay vòng k lần: Thực hiện lặp lại k lần thao tác dịch trái 1 vị trí (Lưu a[0] vào biến tạm, dồn các phần tử còn lại, gán tạm vào a[n-1]).';

// --- TẠO NODE PROBLEM & SOLUTION CHO BÀI 70 ---
MERGE (p70:Problem {id: 'P70'})
SET p70.name = 'Bài 70',
    p70.description = 'Viết chương trình thực hiện những yêu cầu sau:\n1. Tạo ngẫu nhiên mảng một chiều n phần tử nguyên có giá trị chứa trong đoạn [-100, 100] và xuất mảng.\n2. Hãy chuyển các phần tử có trị lẻ về đầu mảng, các phần tử có trị chẵn về cuối mảng. Các phần tử có trị 0 nằm ở giữa.',
    p70.example = 'Nhap n: 10 Mang goc: 3 8 -5 12 7 0 15 4 1 10 Mang sau khi sap xep: 3 -5 7 15 1 0 12 4 8 10';

MERGE (s70:Solution {id: 'S70'})
SET s70.explanation = '1. Tạo và Xuất mảng: Nhập n, sinh ngẫu nhiên trong [-100, 100].\n2. Phân hoạch mảng (Three-way Partitioning): Sắp xếp thành ba nhóm Lẻ | 0 | Chẵn. Dùng thuật toán ba con trỏ (low, mid, high):\n   - Lẻ: swap(a[mid], a[low]), tăng low, tăng mid.\n   - Chẵn: swap(a[mid], a[high]), giảm high.\n   - Bằng 0: Chỉ tăng mid.';

// --- TẠO NODE PROBLEM & SOLUTION CHO BÀI 66 ---
MERGE (p66:Problem {id: 'P66'})
SET p66.name = 'Bài 66',
    p66.description = 'Viết chương trình thực hiện những yêu cầu sau:\n1. Tạo ngẫu nhiên mảng một chiều n phần tử nguyên có giá trị chứa trong đoạn [-100, 100] và xuất mảng.\n2. Dùng một vòng lặp, tìm phần tử có trị nhỏ nhất và lớn nhất của mảng.\n3. Xóa các phần tử trong mảng có trị trùng với giá trị lớn nhất của mảng, trừ phần tử tìm được đầu tiên.',
    p66.example = 'Nhap n: 10  21 1 -68 24 22 -76 -69 0 24 -84 max = 24 min = -84 21 1 -68 24 22 -76 -69 0 -84';

MERGE (s66:Solution {id: 'S66'})
SET s66.explanation = '1. Tạo và Xuất mảng: Nhập n, sinh ngẫu nhiên trong [-100, 100].\n2. Tìm Max/Min (Một vòng lặp): Giả định a[0] là max/min, duyệt từ a[1] và cập nhật maxpos/minpos trong một vòng lặp duy nhất.\n3. Xóa phần tử trùng với Max (trừ lần đầu): Duyệt mảng. Xóa tất cả các phần tử có giá trị Max ngoại trừ phần tử tại maxpos. Áp dụng kỹ thuật dịch chuyển dồn (chú ý giảm n và điều chỉnh con trỏ) hoặc ghi đè.';

// --- TẠO NODE PROBLEM & SOLUTION CHO BÀI 74 ---
MERGE (p74:Problem {id: 'P74'})
SET p74.name = 'Bài 74',
    p74.description = 'Viết chương trình thực hiện những yêu cầu sau:\n1. Tạo mảng một chiều n phần tử nguyên có giá trị nhập vào từ bàn phím.\n2. Thống kê số lần xuất hiện của các phần tử trong mảng.',
    p74.example = 'Nhap n: 10 \nNhap 10 phan tu: 1 2 2 3 4 3 2 5 5 3\n1[1] 2[3] 3[3] 4[1] 5[2]';

MERGE (s74:Solution {id: 'S74'})
SET s74.explanation = '1. Tạo mảng: Nhập n và n phần tử.\n2. Thống kê tần suất xuất hiện: Dùng vòng lặp lồng nhau (Traverse and Count).\n   - Vòng ngoài: Duyệt a[i].\n   - Bước kiểm tra duy nhất: Trước khi đếm, kiểm tra xem a[i] đã xuất hiện ở vị trí j < i chưa. Nếu rồi thì bỏ qua.\n   - Vòng trong: Nếu là duy nhất, đếm tất cả các phần tử trùng với a[i] trong phần còn lại của mảng.\n   - Xuất kết quả theo định dạng: giá trị[tần suất].';

// Chạy sau
// --- TÌM CÁC NODE ĐÃ TẠO ---
MATCH (t:Topic {id: 'T01'})
MATCH (p61:Problem {id: 'P61'})
MATCH (s61:Solution {id: 'S61'})
MATCH (p64:Problem {id: 'P64'})
MATCH (s64:Solution {id: 'S64'})
MATCH (p65:Problem {id: 'P65'})
MATCH (s65:Solution {id: 'S65'})
MATCH (p66:Problem {id: 'P66'})
MATCH (s66:Solution {id: 'S66'})
MATCH (p67:Problem {id: 'P67'})
MATCH (s67:Solution {id: 'S67'})
MATCH (p70:Problem {id: 'P70'})
MATCH (s70:Solution {id: 'S70'})
MATCH (p71:Problem {id: 'P71'})
MATCH (s71:Solution {id: 'S71'})
MATCH (p74:Problem {id: 'P74'})
MATCH (s74:Solution {id: 'S74'})

// --- TẠO MỐI QUAN HỆ ---

// Topic -> Problem -> Solution cho Bài 61
MERGE (t)-[:HAS_PROBLEM]->(p61)
MERGE (p61)-[:HAS_SOLUTION]->(s61)

// Topic -> Problem -> Solution cho Bài 64
MERGE (t)-[:HAS_PROBLEM]->(p64)
MERGE (p64)-[:HAS_SOLUTION]->(s64)

// Bài 65
MERGE (t)-[:HAS_PROBLEM]->(p65)
MERGE (p65)-[:HAS_SOLUTION]->(s65)

// Bài 66
MERGE (t)-[:HAS_PROBLEM]->(p66)
MERGE (p66)-[:HAS_SOLUTION]->(s66)

// Bài 67
MERGE (t)-[:HAS_PROBLEM]->(p67)
MERGE (p67)-[:HAS_SOLUTION]->(s67)

// Bài 70
MERGE (t)-[:HAS_PROBLEM]->(p70)
MERGE (p70)-[:HAS_SOLUTION]->(s70)

// Bài 71
MERGE (t)-[:HAS_PROBLEM]->(p71)
MERGE (p71)-[:HAS_SOLUTION]->(s71)

// Bài 74
MERGE (t)-[:HAS_PROBLEM]->(p74)
MERGE (p74)-[:HAS_SOLUTION]->(s74)
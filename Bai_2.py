transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# (1) PHÂN TÍCH LỖI:
# - transaction.strip() không đổi chuỗi gốc vì chuỗi trong Python là bất biến (immutable), phải gán lại giá trị mới có hiệu lực.
# - Chuỗi thực tế phân tách bằng ký tự "|", việc dùng .split("-") là sai delimiter vì dấu "-" là một phần của mã khóa học (PYTHON-01).
# - Tách sai delimiter khiến mảng "parts" bị chia nhỏ ở những vị trí không mong muốn và làm lệch cấu trúc dữ liệu của các trường khác.
# - Cần .strip() lại từng phần sau khi split() vì các phần tử con vẫn dính khoảng trắng thừa từ chuỗi gốc (ví dụ: "  nguyEN vAn a ").
# - Cần chuyển amount sang kiểu số (int) trước khi định dạng vì chuỗi (str) không hỗ trợ các toán tử định dạng phân tách hàng nghìn.

# (2) SỬA LỖI VÀ CHUẨN HÓA:
transaction = transaction.strip()

parts = transaction.split("|")

name = parts[0].strip().title()
course = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

print("Học viên:", name)
print("Khóa học:", course)
print(f"Số tiền: {amount:,} VND")
print("Trạng thái:", status)

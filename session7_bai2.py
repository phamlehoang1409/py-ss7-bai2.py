# Tính bất biến (Immutable):
# Chuỗi Python không thể thay đổi giá trị gốc
# Các phương thức  chỉ tạo ra bản sao mới :  bắt buộc phải gán lại (=) để lưu thay đổi
# Dấu phân tách : Dữ liệu được nối bằng dấu |, nên cần dùng .split('|') để tách các phần tử
# Dư thừa khoảng trắng: Sau khi tách, mỗi phần tử vẫn còn dính khoảng trắng thừa từ chuỗi gốc
# Cần dùng .strip() lại từng phần tử để dữ liệu sạch sẽ trước khi xử lý
# Chuyển đổi kiểu dữ liệu:
# Số tiền đang ở dạng văn bản phải chuyển sang số mới có thể thực hiện định dạng số học



transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

parts = transaction.strip().split('|')

student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

formatted_amount = f"{amount:,} VNĐ"

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", formatted_amount)
print("Trạng thái:", status)
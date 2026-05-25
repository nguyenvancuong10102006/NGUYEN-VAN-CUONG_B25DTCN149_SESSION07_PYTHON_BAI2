# transaction.strip() không làm hay đổi trực tiếp chuỗi ban đầu: vì chuỗi trong Python là bất biến. .strip() trả về chuỗi mới, nếu không gán lại thì biến transaction vẫn giữ giá trị cũ
# Chuỗi giao dịch thực tế được phân tách bằng ký tự |: trong ví dụ "nguyEN vAn a | PYTHON-01 | 15000000 | paid"
# transaction.split("-") là sai: do dấu phân cách là |, không phải -. Nếu split bằng -, dữ liệu sẽ bị chia sai
# Sau khi tách bằng sai delimiter,dữ lệu trong parts bị lệch: bạn sẽ không lấy đúng được tên học viên, mã khóa học, số tiền, trạng thái
# ccần .strip() lại từng phần sau khi split(): vì mỗi phần có thể còn khoảng trắng thừa ở đầu/cuối
# cần chuyển amount từ chuỗi sang số trước khi định dạng tiền: để dùng format số nguyên với dấu phẩy phân cách hàng nghìn ("{:,}")

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
transaction = transaction.strip()
parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

amount_str = "{:,}".format(amount) + " VND"

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount_str)
print("Trạng thái:", status)

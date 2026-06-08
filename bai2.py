employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
#  Lấy mã nhân viên (Thay index 0 bằng key đúng)
employee_id = employee["employee_id"]
# Lấy họ tên nhân viên (Sửa từ "name" thành "full_name")
full_name = employee["full_name"]
# Cập nhật trạng thái nhân viên (Sửa đúng key "status")
employee["status"] = "official"
# Thêm lương cơ bản (Gán trực tiếp key-value mới, không dùng append)
employee["base_salary"] = 15000000
# Xóa thông tin phòng ban (Sửa từ "team" thành "department")
del employee["department"]
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)
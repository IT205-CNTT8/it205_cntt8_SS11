product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
# Lấy tên sản phẩm (Sửa index từ 2 thành 1)
product_name = product_info[1]
#  Đếm số lượng thông tin sản phẩm (Sửa từ .length() thành len())
product_length = len(product_info)
#Cập nhật giá bán bằng cách tạo tuple mới (Giữ nguyên index 0, 1, 2 và thay giá mới vào index 3)
product_info_updated = (product_info[0], product_info[1], product_info[2], 279000)
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info_updated)
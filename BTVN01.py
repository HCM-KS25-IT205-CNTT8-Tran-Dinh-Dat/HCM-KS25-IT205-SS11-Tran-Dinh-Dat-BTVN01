# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Tạo tuple mới để cập nhật giá bán
product_info = (product_info[0],product_info[1], product_info[2], 279000)

# Hiển thị kết quả
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)

# product_info ban đầu có 4 phần tử
# Phần tử "SP001" đang nằm ở index 1
# Vì sao dòng sau lấy sai mã sản phẩm?
# product_code = product_info[1]
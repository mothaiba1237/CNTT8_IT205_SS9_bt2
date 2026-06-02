# (1) PHÂN TÍCH LỖI

# Sau khi insert(0, "GE100-FAST"):
# ['GE100-FAST', 'GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']

# GE102-WRONG nằm ở index 2 nên sửa ở index 1 là sai.

# GE102-WRONG nằm ở index 2.

# pop(3) xóa theo vị trí nên không phù hợp với yêu cầu
# xóa theo mã đơn hàng.

# Muốn xóa GE103-CANCEL:
# express_orders.remove("GE103-CANCEL")

# pop() không truyền index sẽ lấy phần tử cuối.

# current_order = express_orders.pop()
# lấy GE104 thay vì GE100-FAST.

# Muốn lấy đơn hàng đầu tiên:
# current_order = express_orders.pop(0)


# (2) SỬA LỖI

express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

express_orders.append("GE104")

express_orders.insert(0, "GE100-FAST")

express_orders[2] = "GE102-UPDATED"

express_orders.remove("GE103-CANCEL")

current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
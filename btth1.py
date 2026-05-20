total_amount = int(input('Nhập tổng tiền hóa đơn ban đầu: '))

if total_amount >= 500000:
    discount_amount = total_amount * 0.1
else:
    discount_amount = 0

last_amount = total_amount - discount_amount

print('--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---')
print(f'Số tiền được giảm giá: {discount_amount} VND')
print(f'Tổng tiền khách phải trả: {last_amount} VND')
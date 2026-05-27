order_list = ["GE001", "GE002", "GE003"]

while True:

    print('''
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
''')
    
    choice = input('Nhập lựa chọn của bạn: ')

    if not choice.isdigit():
        print('Dữ liệu không hợp lệ !')
        continue

    match choice:

        case 1:

            if order_list == []:
                print('Danh sách đơn hàng hiện đang trống.')
            else:
            
                print('Danh sách đơn hàng hiện tại: ')
                for index, order in enumerate(order_list):
                    print(f'{index + 1}. {order}')  

        case 2:

            new_order = input('Nhập mã đơn hàng mới: ').strip().upper()

            order_list.append(new_order)

            print('Thêm đơn hàng thành công !')

        case 3:

            order_id = input('Nhập đơn hàng cần xóa: ')

            if not order_id in order_list:
                print('Không tìm thấy mã đơn hàng cần xóa')

            else:

                order_list.remove(order_id)

                print('Xóa đơn hàng thành công !')

        case 4:
            print('Thoát chương trình ...')
            break

        case _:
            print('Vui lòng chọn lại ...')
            

            




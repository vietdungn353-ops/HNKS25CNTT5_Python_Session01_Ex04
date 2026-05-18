#  - Input: đầu vào dữ liệu gồm 3 phần: Mã bệnh nhân kiểu "str", 
#  - Nhiệt độ cơ thể kiểu "float" và Nhịp tim kiểu "int"
# 
# 2 cách ép kiểu dữ liệu                   | Số lượng biến cần | Ngắn gọn | Khả năng debug
# ép trực tiếp biến                        | ít biến           | Ngắn gọn | Khó dò lỗi
# lưu tạm vào 1 biến trước rồi mới ép kiểu | Nhiều biến hơn    | Dài hơn  | Dễ debug vì kiểm tra đc dữ liệu gốc
#  - Chốt: Sử dụng cách 2:Trong môi trường bệnh viện nên dùng giải pháp lưu tạm rồi mới ép kiểu vì dữ liệu bệnh 
# nhân cần độ chính xác cao và dễ kiểm tra lỗi. Cách này giúp debug, kiểm soát dữ liệu nhập sai và bảo trì hệ 
# thống an toàn hơn.

Patient_id = input("Hãy nhập mã bệnh nhân: ")
Temperature = input("Hãy nhập nhiệt độ cơ thể: ")
Heartbeat = input("Hãy nhập nhịp tim: ")

Temperature_type = float(Temperature)
Heartbeat_type = int(Heartbeat)

print(f"""
        --- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---
        Mã bệnh nhân: {Patient_id}
        Nhiệt độ cơ thể: {Temperature_type}
        => Kiểu dữ liệu hệ thống ghi nhận: {type(Temperature_type)}
        Nhịp tim: {Heartbeat_type} nhịp/phút
        => Kiểu dữ liệu hệ thống ghi nhận: {type(Heartbeat_type)}
        -----------------------------------------------------------
        Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!
    """)

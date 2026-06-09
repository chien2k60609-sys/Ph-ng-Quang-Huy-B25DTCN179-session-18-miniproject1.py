orders = [
    {
        "id": "HD01",
        "name": "Dai ly Hoang Long",
        "price": 45000000,
        "status": "Paid"
    },
    {
        "id": "HD02",
        "name": "Tap hoa Minh Thu",
        "price": 15000000,
        "status": "Unpaid"
    }
]


def find_order_index(order_id):
    order_id = order_id.strip().upper()

    for i in range(len(orders)):
        if orders[i]["id"] == order_id:
            return i

    return -1


def display_orders():
    if len(orders) == 0:
        print("Danh sách đơn hàng đang trống!")
        return

    print("\n===== DANH SÁCH ĐƠN HÀNG =====")
    print(f"{'Mã ĐH':<10}{'Tên Đại Lý':<25}{'Giá Trị(VND)':>15}{'Trạng Thái':>15}")

    for order in orders:
        print(
            f"{order['id']:<10}"
            f"{order['name']:<25}"
            f"{order['price']:>15,}"
            f"{order['status']:>15}"
        )


def add_order():
    print("\n===== THÊM ĐƠN HÀNG MỚI =====")

    while True:
        order_id = input("Nhập mã đơn hàng: ").strip().upper()
        if order_id != "":
            break
        print("Mã đơn hàng không được để trống!")

    if find_order_index(order_id) != -1:
        print("ERR-01: Mã đơn hàng đã tồn tại!")
        return

    while True:
        agency_name = input("Nhập tên đại lý: ").strip()
        if agency_name != "":
            break
        print("Tên đại lý không được để trống!")

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng: "))

            if price > 0:
                break

            print("Giá trị đơn hàng phải lớn hơn 0!")

        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")

    orders.append({
        "id": order_id,
        "name": agency_name,
        "price": price,
        "status": "Unpaid"
    })

    print("Thêm đơn hàng thành công!")


def update_payment_status():
    print("\n===== CẬP NHẬT THANH TOÁN =====")

    order_id = input("Nhập mã đơn hàng: ").strip().upper()

    index = find_order_index(order_id)

    if index == -1:
        print("ERR-03: Không tìm thấy đơn hàng!")
        return

    if orders[index]["status"] == "Paid":
        print("ERR-04: Đơn hàng đã được thanh toán trước đó!")
        return

    orders[index]["status"] = "Paid"
    print("Cập nhật trạng thái thanh toán thành công!")


def calculate_revenue():
    total_revenue = 0

    for order in orders:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    discount_percent = 5 if total_revenue >= 100000000 else 0
    discount_amount = total_revenue * discount_percent / 100

    return total_revenue, discount_percent, discount_amount


def show_revenue_report():
    revenue, discount_percent, discount_amount = calculate_revenue()

    print("\n===== BÁO CÁO DOANH THU =====")
    print(f"Tổng doanh thu thực tế : {revenue:,.0f} VND")
    print(f"Chiết khấu áp dụng     : {discount_percent}%")
    print(f"Tiền chiết khấu        : {discount_amount:,.0f} VND")


def main():
    while True:
        print("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG =====
1. Xem danh sách đơn hàng
2. Tạo mới đơn hàng
3. Cập nhật trạng thái thanh toán
4. Tính doanh thu & chiết khấu
5. Thoát chương trình
====================================
""")
        choice = int(input("Chọn chức năng (1-5): "))

        match choice:
            case 1:
                display_orders()
            case 2:
                add_order()
            case 3:
                update_payment_status()
            case 4:
                show_revenue_report()

            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()
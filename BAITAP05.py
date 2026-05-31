""" 
    Input: Người dùng nhập lựa chọn menu
    Output: 
    Hiển thị danh sách sản phẩm và trạng thái tồn kho.
    Thông báo bán hàng, đổi trả, nhập kho hoặc giảm giá thành công
    Thông báo lỗi khi dữ liệu không hợp lệ
    Hiển thị số tiền thanh toán hoặc số tiền hoàn lại
    Thông báo thoát chương trình
    Đề xuất giải pháp
    Sử dụng list để lưu danh sách sản phẩm và dictionary để lưu thông tin từng sản phẩm.
    Sử dụng vòng lặp while True để hiển thị menu liên tục cho đến khi người dùng chọn thoát.
    Khi nhập mã sản phẩm, dùng .strip().upper() để chuẩn hóa dữ liệu.
    Dùng vòng lặp for để tìm sản phẩm theo mã.
    Kiểm tra dữ liệu nhập vào bằng isdigit() kết hợp với các điều kiện if/else.
    Cập nhật lại số lượng tồn kho, số lượng bán, số lượng đổi trả và giảm giá khi thao tác thành công.
    Hiển thị thông báo phù hợp cho từng trường hợp hợp lệ hoặc không hợp lệ.
 """

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":

        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")

        else:
            print("\nDanh sách sản phẩm hiện tại:")

            for index, product in enumerate(product_list, start=1):

                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{index}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Đổi trả: {product['returned']} | "
                    f"Giảm giá: {product['discount']}% | "
                    f"Trạng thái: {status}"
                )

    elif choice == "2":

        product_id = input(
            "Nhập mã sản phẩm khách muốn mua: "
        ).strip().upper()

        product = None

        for item in product_list:
            if item["product_id"] == product_id:
                product = item
                break

        if product is None:
            print("Không tìm thấy sản phẩm cần bán")

        else:

            quantity_buy = input(
                "Nhập số lượng khách mua: "
            ).strip()

            if not quantity_buy.isdigit() or int(quantity_buy) <= 0:
                print("Số lượng mua không hợp lệ")

            else:

                quantity_buy = int(quantity_buy)

                if quantity_buy > product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")

                else:

                    discount_price = (
                        product["price"]
                        * (100 - product["discount"])
                        / 100
                    )

                    total_money = discount_price * quantity_buy

                    product["quantity"] -= quantity_buy
                    product["sold"] += quantity_buy

                    print("Bán sản phẩm thành công")
                    print(f"Tổng tiền khách cần thanh toán: {total_money}")

    elif choice == "3":

        product_id = input(
            "Nhập mã sản phẩm khách muốn đổi/trả: "
        ).strip().upper()

        product = None

        for item in product_list:
            if item["product_id"] == product_id:
                product = item
                break

        if product is None:
            print("Không tìm thấy sản phẩm cần đổi trả")

        else:

            return_quantity = input(
                "Nhập số lượng đổi/trả: "
            ).strip()

            if not return_quantity.isdigit() or int(return_quantity) <= 0:
                print("Số lượng đổi/trả không hợp lệ")

            else:

                return_quantity = int(return_quantity)

                if return_quantity > product["sold"]:
                    print(
                        "Số lượng đổi/trả không được vượt quá số lượng đã bán"
                    )

                else:

                    product["sold"] -= return_quantity
                    product["quantity"] += return_quantity
                    product["returned"] += return_quantity

                    refund_price = (
                        product["price"]
                        * (100 - product["discount"])
                        / 100
                    )

                    refund_money = refund_price * return_quantity

                    print("Đổi trả thành công")
                    print(f"Số tiền hoàn lại: {refund_money}")

    elif choice == "4":

        product_id = input(
            "Nhập mã sản phẩm cần áp dụng giảm giá: "
        ).strip().upper()

        product = None

        for item in product_list:
            if item["product_id"] == product_id:
                product = item
                break

        if product is None:
            print("Không tìm thấy sản phẩm")

        else:

            discount = input(
                "Nhập phần trăm giảm giá: "
            ).strip()

            if not discount.isdigit():
                print("Phần trăm giảm giá không hợp lệ")

            else:

                discount = int(discount)
                if discount < 0 or discount > 70:
                    print("Phần trăm giảm giá không hợp lệ")
                else:
                    product["discount"] = discount
                    print(
                        f"Đã cập nhật giảm giá {discount}% cho sản phẩm"
                    )

    elif choice == "5":
        product_id = input(
            "Nhập mã sản phẩm cần nhập thêm: "
        ).strip().upper()

        product = None

        for item in product_list:
            if item["product_id"] == product_id:
                product = item
                break

        if product is None:
            print("Không tìm thấy sản phẩm cần nhập kho")

        else:
            quantity_add = input(
                "Nhập số lượng nhập thêm: "
            ).strip()

            if not quantity_add.isdigit() or int(quantity_add) <= 0:
                print("Số lượng nhập kho không hợp lệ")

            else:
                quantity_add = int(quantity_add)

                product["quantity"] += quantity_add

                print("Nhập kho thành công")
                print(
                    f"Tồn kho hiện tại: {product['quantity']}"
                )

    elif choice == "6":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
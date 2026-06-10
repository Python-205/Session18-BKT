products = [
    {'id': '1', 'name': 'Coca Cola', 'price': 15000},
    {'id': '2', 'name': 'Bánh mì', 'price': 20000}
]


def show_products(products_list):
    if len(products_list) == 0:
        print("Cửa hàng hiện chưa có sản phẩm nào!")
        return

    print("\n===== DANH SÁCH SẢN PHẨM =====")
    print(f"{'ID':<10}{'Tên sản phẩm':<25}{'Giá bán':<15}")

    for product in products_list:
        print(f"{product['id']:<10}{product['name']:<25}{product['price']:<15}")


def add_product(products_list):

    while True:
        product_id = input("Nhập ID sản phẩm: ").strip()

        if product_id == "":
            print("ID không được để trống!")
        else:
            break

    while True:
        product_name = input("Nhập tên sản phẩm: ").strip()

        if product_name == "":
            print("Tên sản phẩm không được để trống!")
        else:
            break

    while True:
        try:
            product_price = int(input("Nhập giá bán: "))

            if product_price <= 0:
                print("Giá bán phải lớn hơn 0!")
            else:
                break

        except:
            print("Giá bán phải là số nguyên!")

    new_product = {
        'id': product_id,
        'name': product_name,
        'price': product_price
    }

    products_list.append(new_product)

    print("Thêm sản phẩm thành công!")


def update_price(products_list):

    update_id = input("Nhập ID sản phẩm cần cập nhật: ").strip()

    for product in products_list:

        if product['id'] == update_id:

            while True:
                try:
                    new_price = int(input("Nhập giá mới: "))

                    if new_price <= 0:
                        print("Giá phải lớn hơn 0!")
                    else:
                        break

                except:
                    print("Giá phải là số nguyên!")

            product['price'] = new_price

            print("Cập nhật giá thành công!")
            return

    print(f"Không tìm thấy sản phẩm có mã {update_id}!")


while True:
    print("\n======= MENU QUẢN LÝ =======")
    print("1. Hiển thị danh sách")
    print("2. Thêm mới sản phẩm")
    print("3. Cập nhật giá")
    print("4. Thoát")
    print("==============================")

    choice = input("Mời bạn chọn chức năng: ")

    match choice:

        case "1":
            show_products(products)

        case "2":
            add_product(products)

        case "3":
            update_price(products)

        case "4":
            print("\nCảm ơn bạn đã sử dụng phần mềm!")
            print("[Chương trình kết thúc]")
            break

        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1-4.")
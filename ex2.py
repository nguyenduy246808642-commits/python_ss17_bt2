import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_labels():
    print("--- DANH SÁCH TEM NHÃN ---")

    for product in product_list:
        try:
            data = product.split("-")

            if len(data) < 4:
                print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")
                continue

            product_id = data[0]
            name = data[1]
            price = int(data[2])
            rating = float(data[3])

            info = {
                "id": f"{product_id:<10}",
                "name": name,
                "price": f"{price:,}",
                "rating": rating
            }

            template = "Mã: {id} | Tên: {name:<20} | Giá: {price} VND | Rating: {rating}*"

            print(template.format_map(info))

        except ValueError:
            print(f"Bỏ qua sản phẩm {data[0]} do dữ liệu không hợp lệ")


def product_key(product):
    data = product.split("-")

    if len(data) < 4:
        return (float("inf"), float("inf"))

    try:
        price = data[2]
        rating = data[3]

        if not price.isdigit():
            return (float("inf"), float("inf"))

        return (-float(rating), int(price))

    except ValueError:
        return (float("inf"), float("inf"))


def smart_sort():
    print("--- SẮP XẾP SẢN PHẨM ---")

    product_list.sort(key=product_key)

    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, product in enumerate(product_list, start=1):
        print(f"{index}. {product}")


def calculate_total_inventory():
    print("--- TỔNG GIÁ TRỊ KHO ---")

    prices = []

    for product in product_list:
        try:
            data = product.split("-")

            if len(data) < 4:
                print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")
                continue

            if not data[2].isdigit():
                print(f"Bỏ qua sản phẩm {data[0]} do giá tiền không hợp lệ")
                continue

            prices.append(int(data[2]))

        except IndexError:
            print("Dữ liệu lỗi")
            continue

    total = functools.reduce(lambda acc, x: acc + x, prices, 0)

    return total


def main():
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("================================================")

        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                display_labels()

            case "2":
                smart_sort()

            case "3":
                total = calculate_total_inventory()
                print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND")

            case "4":
                print("Đóng hệ thống thành công!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()
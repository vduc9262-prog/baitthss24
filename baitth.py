class Drink:

    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


def display_menu():

    print("\n--- DANH SÁCH ĐỒ UỐNG ---")
    print("-" * 70)

    for drink in menu:

        status = "Đang bán"
        if not drink.is_available:
            status = "Ngừng bán"

        print(f"{drink.code:<8}{drink.name:<20}{drink.price:<12}{status}")


def add_drink():

    code = input("Nhập mã món: ").strip()

    for drink in menu:
        if drink.code == code:
            print("Mã món đã tồn tại trong hệ thống!")
            return

    name = input("Nhập tên món: ").strip()

    try:
        price = int(input("Nhập giá bán: "))
    except ValueError:
        print("Giá bán không hợp lệ!")
        return

    if price <= 0:
        print("Giá bán không hợp lệ!")
        return

    new_drink = Drink(code, name, price)

    menu.append(new_drink)

    print("Thành công thêm món !")


def update_status():

    code = input("Nhập mã món cần cập nhật: ").strip()

    for drink in menu:

        if drink.code == code:

            drink.toggle_available()

            status = "Đang bán"

            if not drink.is_available:
                status = "Ngừng bán"

            print(f"Đã cập nhật trạng thái món {code}")

            print(f"Trạng thái hiện tại: {status}")

            return

    print("Không tìm thấy món có mã này!")



def main():
    while True:

        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("=" * 50)

        try:
            choice = int(
                input("Chọn chức năng (1-4): ")
            )
        except ValueError:
            print("Vui lòng nhập số!")
            continue

        match choice:

            case 1:
                display_menu()

            case 2:
                add_drink()

            case 3:
                update_status()

            case 4:
                print("Thoát chương trình!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")

main()
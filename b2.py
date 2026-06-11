"""
Highlands Mini POS CLI.
"""

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000},
}


class ItemNotFoundError(Exception):
    """Raised when drink code does not exist."""


class InvalidQuantityError(Exception):
    """Raised when quantity is invalid."""


class HighlandsPOS:
    """Represent Highlands POS system."""

    def __init__(self):
        """Initialize empty order."""
        self.current_order = []

    def view_menu(self):
        """Display drink menu."""
        print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

        for code, item in DRINK_MENU.items():
            print(f"[{code}] - " f"{item['name']} - " f"{item['price']:,} VNĐ")

    def add_to_order(self, drink_code, quantity):
        """
        Add item to order.

        Args:
            drink_code (str)
            quantity (int)

        Raises:
            ItemNotFoundError
            InvalidQuantityError
        """
        drink_code = drink_code.strip().upper()

        if drink_code not in DRINK_MENU:
            raise ItemNotFoundError

        if quantity <= 0:
            raise InvalidQuantityError

        self.current_order.append(
            {
                "code": drink_code,
                "quantity": quantity,
            }
        )

        logging.info(
            "Added %s of %s to order",
            quantity,
            drink_code,
        )

    def calculate_total(self):
        """
        Calculate order total.

        Returns:
            int
        """
        total = 0

        for item in self.current_order:
            code = item["code"]
            quantity = item["quantity"]

            total += DRINK_MENU[code]["price"] * quantity

        return total

    def view_order(self):
        """Display order detail."""
        if not self.current_order:
            print("Giỏ hàng trống, vui lòng " "chọn món (Chức năng 2).")
            return

        print("\n--- GIỎ HÀNG HIỆN TẠI ---")
        print("Mã SP | Tên đồ uống | Đơn giá " "| Số lượng | Thành tiền")
        print("-" * 64)

        for item in self.current_order:
            code = item["code"]
            quantity = item["quantity"]

            name = DRINK_MENU[code]["name"]
            price = DRINK_MENU[code]["price"]
            subtotal = price * quantity

            print(
                f"{code:<5} | "
                f"{name:<18} | "
                f"{price:>7,} | "
                f"{quantity:^8} | "
                f"{subtotal:>8,} VNĐ"
            )

        print("-" * 64)

        print(f"Tổng tiền cần thanh toán: " f"{self.calculate_total():,} VNĐ")

    def checkout(self):
        """Process checkout."""
        if not self.current_order:
            print("Giỏ hàng trống, vui lòng " "chọn món (Chức năng 2).")
            return

        total = self.calculate_total()

        print("\n--- THANH TOÁN ---")
        print(f"Tổng tiền cần thanh toán: " f"{total:,} VNĐ")

        confirm = input(f"Xác nhận thanh toán " f"{total:,} VNĐ? (y/n): ").lower()

        if confirm == "y":
            print("Thanh toán thành công.")

            logging.info("Checkout successful")

            self.current_order.clear()

            print("Giỏ hàng đã được làm trống.")

        elif confirm == "n":
            print("Đã hủy thao tác thanh toán. " "Quay lại menu chính.")

        else:
            print("Lựa chọn không hợp lệ. " "Thanh toán đã bị hủy.")


def add_item_cli(pos):
    """Handle add item menu."""
    print("\n--- THÊM MÓN VÀO GIỎ ---")

    try:
        drink_code = input("Nhập mã đồ uống: ")

        quantity = int(input("Nhập số lượng: "))

        pos.add_to_order(
            drink_code,
            quantity,
        )

        code = drink_code.strip().upper()

        print(f"Đã thêm {quantity} x " f"{DRINK_MENU[code]['name']} " f"vào giỏ hàng.")

    except ValueError:
        logging.error("ValueError - Invalid quantity input")

        print("Vui lòng nhập số lượng " "là một số nguyên!")

    except ItemNotFoundError:
        code = drink_code.strip().upper()

        logging.warning(
            "ItemNotFoundError - Code: %s",
            code,
        )

        print("Mã đồ uống không hợp lệ, " "vui lòng kiểm tra lại thực đơn!")

    except InvalidQuantityError:
        logging.warning(
            "InvalidQuantityError - " "Quantity: %s",
            quantity,
        )

        print("Số lượng phải lớn hơn 0!")


def display_menu():
    """Display main menu."""
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def main():
    """Program entry point."""
    pos = HighlandsPOS()

    while True:
        display_menu()

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            pos.view_menu()

        elif choice == "2":
            add_item_cli(pos)

        elif choice == "3":
            pos.view_order()

        elif choice == "4":
            pos.checkout()

        elif choice == "5":
            logging.info("Cashier logged out. " "System shutdown.")

            print("Đã thoát ca làm việc. " "Hẹn gặp lại!")
            break

        else:
            print("Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()

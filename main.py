class InventoryItem:
    def __init__(self, id, name, category, quantity):
        self.id = id
        self.name = name
        self.category = category
        self. quantity = quantity
        
        self.unit_price = 0
        self.storage_fee = 0
        self.inventory_type = ""
        
        self.calculate_inventory_value()
        self.classify_inventory()
        
    def calculate_inventory_value(self):
        self.total_inventory_value = self.quantity * self.unit_price + self.storage_fee
        
    def classify_inventory(self):
        if self.total_inventory_value > 50000000:
            self.inventory_type = "Rất cao"
        elif self.total_inventory_value > 20000000:
            self.inventory_type = "Cao"
        elif self.total_inventory_value > 5000000:
            self.inventory_type = "Trung bình"
        else:
            self.inventory_type = "Thấp"
            
class InventoryManager:
    def __init__(self):
        self.items =[]
    
    def add_item():
        print("/n===Thêm sản phẩm===")
        
        id = input("Nhập mã hàng hóa: ")
        name = input("Nhập tên hàng hóa: ")
        
        if id == "":
            print("Mã không được để trống")
            return
        
        if name == "":
            print("Tên không được để trống")
            return
        
        category = input("Danh mục hàng hóa: ")
        if category == "":
            print("Danh mục không được để trống")
            return
        
        try:
            quantity = int(input("Số lượng tồn kho: "))
            if quantity >= 0 or quantity == 100000:
                print("Danh mục không được để trống")
                return
        except NameError:
            print("Dữ liệu không hợp lệ")
        
        try:
            unit_price = int(input("Đơn giá nhập: "))
            if unit_price < 0:
                print("Đơn giá phải lớn hơn 0")
                return
        except NameError:
            print("Dữ liệu không hợp lệ")
        
        
        try:
            storage_fee = input("Chi phí lưu kho")
            if storage_fee < 0:
                print("Đơn giá phải lớn hơn 0")
                return
        except NameError:
            print("Dữ liệu không hợp lệ")
        
        dict_items = {
            id,
            name,
            category,
            quantity,
            unit_price,storage_fee
        }
        
        dict_items.append()
        
    def show_all():
        pass


def menu():
    print('=========MENU=========')
    print('''
1. Hiển thị danh sách hàng hóa
2. Thêm hàng hóa mới
3. Cập nhật hàng hóa
4. Xóa hàng hóa
5. Tìm kiếm hàng hóa
6. Thoát
======================''')

def main():
    while True:
        menu()
        choice = input('Nhập lựa chọn của bạn: ')
        
        match choice:
            case "1":
                InventoryManager.add_item()
            case "2":
                InventoryManager.show_all()
            case "3":
                pass
            case "4":
                pass
            case "5":
                pass
            case "6":
                print("Thoát chương trình")
                break
            case _:
                print("Vui lòng nhập lại!")
main()
class DeliveryOrder:
    def __init__(self, id, customer_name, delivery_address, distance_km, cost_per_km, package_weight, extra_fee):
        self.id = id
        self.customer_name = customer_name
        self.delivery_address = delivery_address
        self.distance_km = distance_km
        self.cost_per_km = cost_per_km
        self.package_weight = package_weight
        self.extra_fee = extra_fee
        self.total_delivery_fee = 0
        self.delivery_type = ""
        
        self.caculate_delivery_fee()
        self.classify_delivery()
        
    def caculate_delivery_fee(self):
        self.total_delivery_fee = self.distance_km * self.cost_per_km + self.extra_fee
        
    def classify_delivery(self):
        if self.total_delivery_fee < 50000:
            self.delivery_type = "Gần"
            
        elif self.total_delivery_fee >= 50000 or self.total_delivery_fee < 150000:
            self.delivery_type = "Trung bình"
            
        elif self.total_delivery_fee >= 150000 or self.total_delivery_fee < 500000:
            self.delivery_type = "Xa"
            
        elif self.total_delivery_fee >= 500000:
            self.delivery_type = "Rất xa"
            
class DeliveryOrderManager:
    def __init__(self):
        self.orders = []
        
    def add_order(self):
        id_intput = input("nhập mã đơn hàng: ").strip()
        found = False
        for order in self.orders:
            if order.id == id_intput:
                found = True
                
        if found:
            print("mã đơn hàng không được trùng")
            return
        
        if not id_intput:
            print("mã đơn hàng không được để trống")
            return
        
        custumer_name_input = input("nhập tên khách hàng: ")
        if not custumer_name_input:
            print("tên khách hàng không được để trống")
            return
        
        delivery_address_input = input("nhập địa chỉ giao hàng: ")
        if not delivery_address_input:
            print("địa chỉ giao hàng không được để trống")
            return
        
        distance_km_input = int(input("nhập khoảng cách giao hàng: "))
        if not distance_km_input:
            print("khoảng giao hàng không được để trống")
            return
        
        if distance_km_input < 0:
            print("khoảng cách giao hàng phải lớn hơn 0")
            return
        
        cost_per_km_input = int(input("nhập đơn giá/km: "))
        if cost_per_km_input < 0:
            print("khoảng cách giao hàng phải lớn hơn hoặc bằng 0")
            return
        
        package_weight_input = int(input("nhập khối lượng kiện hàng: "))
        if package_weight_input < 0:
            print("khối lượng kiện hàng phải lớn hơn 0")
            return
        
        extra_fee_input = int(input("nhập phụ phí: "))
        if extra_fee_input < 0:
            print("phụ phí phải lớn hơn hoặc bằng 0")
            return

        self.orders()

        order = self.orders[id_intput, custumer_name_input, delivery_address_input, distance_km_input, 
                cost_per_km_input, package_weight_input, extra_fee_input]
        self.orders.append(order)
        print("đã thêm đơn giao hàng thành công!")
        
    def show_all(self):
        if len(self.orders) == 0:
            print("danh sách rỗng")
            return
        print("="*200)
        print(f"{'Mã đơn hàng':<10}|{'Tên khách hàng':<20}|{'Địa chỉ giao hàng':<30}|{'Khoảng cách giao hàng':<35}|{'Đơn giá/km':<10}|{'Khối lượng':<8}|{'Phụ phí':<10}|{'Tổng phí':<15}|{'Phân loại phí':<15}")
        print("="*200)
        for order in self.orders:
            print(f"{order.id:<10}|{order.custonmer_name:<20}|{order.delivery_address:<30}|{order.distance_km:<35}|{order.cost_per_km:<10,}|{order.package_weight:<8}|{order.extra_fee:<10,}|{order.total_delivery_fee:<15,}|{order.delivery_type:<15}")

    def update_orders(self):
        id_intput = input("nhập mã đơn hàng cần chỉnh sửa: ").strip()
        found = False
        for order in self.orders:
            if order.id == id_intput:
                found = order
        
        if not found:
            print("không tìm thấy id")
            return
        
        

manager_order = DeliveryOrderManager()
while True:
    print("\n==================MENU======================")
    print("1. Hiển thị danh sách giao hàng")
    print("2. Thêm đơn giao hàng mới")
    print("3. Cập nhật đơn giao hàng")
    print("4. Xóa đơn giao hàng")
    print("5. Tìm kiếm đơn hàng")
    print("6. Thoát")
    print("================================================")
    choice = input("nhập lựa chọn của bạn: ")
    
    match choice:
        case "1":
            manager_order.show_all()
        case "2":
            manager_order.add_order()
        case "3":
            print("3")
        case "4":
            print("4")
        case "5":
            print("5")
        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống vận chuyển!")
            break
        case _:
            print("lựa chọn không hợp lệ, vui lòng nhập lại (1 - 6)")
            
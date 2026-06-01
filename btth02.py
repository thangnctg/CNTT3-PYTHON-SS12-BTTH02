saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    print("========================================================")
    
    choice = input("Mời bạn chọn chức năng (1-7): ").strip()
    
    if choice not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue
        
    if choice == "1":
        if not saving_accounts:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("Danh sách sổ tiết kiệm:")
            for index, account in enumerate(saving_accounts, start=1):
                print(f"{index}. Mã sổ: {account['account_id']} | "
                      f"Khách hàng: {account['customer_name']} | "
                      f"Số tiền gửi: {account['balance']} | "
                      f"Kỳ hạn: {account['term_months']} tháng | "
                      f"Lãi suất: {account['interest_rate']}%/năm | "
                      f"Trạng thái: {account['status']}")
                      
    elif choice == "2":
        account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        
        id_exists = False
        for account in saving_accounts:
            if account["account_id"] == account_id:
                id_exists = True
                break
        if id_exists:
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue
            
        customer_name = input("Nhập tên khách hàng: ").strip()
        if not customer_name:
            print("Tên khách hàng không được để trống")
            continue
            
        try:
            balance = int(input("Nhập số tiền gửi: "))
            term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
            
        if balance <= 0 or term_months <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
            
        try:
            interest_rate = float(input("Nhập lãi suất năm: "))
        except ValueError:
            print("Lãi suất không hợp lệ!")
            continue
            
        if interest_rate <= 0:
            print("Lãi suất không hợp lệ!")
            continue
            
        new_account = {
            "account_id": account_id,
            "customer_name": customer_name,
            "balance": balance,
            "term_months": term_months,
            "interest_rate": interest_rate,
            "status": "active"
        }
        saving_accounts.append(new_account)
        print("Mở sổ tiết kiệm mới thành công!")

    elif choice == "3":
        account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
        
        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break
                
        if found_account is None:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue
            
        if found_account["status"] == "closed":
            print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
            continue
            
        new_name = input("Nhập tên khách hàng mới: ").strip()
        if not new_name:
            print("Tên khách hàng không được để trống")
            continue
            
        try:
            new_balance = int(input("Nhập số tiền gửi mới: "))
            new_term = int(input("Nhập kỳ hạn mới theo tháng: "))
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
            
        if new_balance <= 0 or new_term <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
            
        try:
            new_rate = float(input("Nhập lãi suất năm mới: "))
        except ValueError:
            print("Lãi suất không hợp lệ!")
            continue
            
        if new_rate <= 0:
            print("Lãi suất không hợp lệ!")
            continue
            
        found_account["customer_name"] = new_name
        found_account["balance"] = new_balance
        found_account["term_months"] = new_term
        found_account["interest_rate"] = new_rate
        print("Cập nhật thông tin sổ tiết kiệm thành công!")

    elif choice == "4":
        account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
        
        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break
                
        if found_account is None:
            print("Không tìm thấy mã sổ tiết kiệm")
        else:
            found_account["status"] = "closed"
            print("Tất toán sổ tiết kiệm thành công!")

    elif choice == "5":
        account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
        
        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break
                
        if found_account is None:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue
            
        if found_account["status"] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            continue
            
        interest = found_account["balance"] * found_account["interest_rate"] / 100 * found_account["term_months"] / 12
        total_maturity = found_account["balance"] + interest
        
        print(f"Tiền lãi dự kiến khi đến hạn: {interest} VND")
        print(f"Tổng tiền nhận khi đến hạn: {total_maturity} VND")

    elif choice == "6":
        account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
        
        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break
                
        if found_account is None:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue
            
        if found_account["status"] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            continue
            
        try:
            months_spent = int(input("Nhập số tháng thực gửi: "))
        except ValueError:
            print("Số tháng thực gửi không hợp lệ!")
            continue
            
        if months_spent <= 0:
            print("Số tháng thực gửi không hợp lệ!")
            continue
            
        if months_spent < found_account["term_months"]:
            applied_rate = 0.5
            print("Thông báo: Khách hàng rút trước hạn. Áp dụng lãi suất không kỳ hạn 0.5%/năm.")
        else:
            applied_rate = found_account["interest_rate"]
            print(f"Thông báo: Khách hàng rút đúng/sau hạn. Áp dụng lãi suất kỳ hạn ban đầu {applied_rate}%/năm.")
            
        actual_interest = found_account["balance"] * applied_rate / 100 * months_spent / 12
        total_received = found_account["balance"] + actual_interest
        
        print(f"Tiền lãi thực nhận: {actual_interest} VND")
        print(f"Tổng tiền thực nhận: {total_received} VND")

    elif choice == "7":
        print("Cảm ơn bạn đã sử dụng hệ thống TechBank. Tạm biệt!")
        break
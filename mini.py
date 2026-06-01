parking_lot = []
current_id = 1

PRICE_MOTORBIKE = 5000
PRICE_CAR = 20000

while True:
    print("\n" + "="*45)
    print("  HỆ THỐNG QUẢN LÝ BÃI XE THÔNG MINH  ")
    print("="*45)
    print("1. Xe vào bãi (Check-in)")
    print("2. Báo cáo tồn kho (In danh sách)")
    print("3. Tìm kiếm xe")
    print("4. Xe ra bãi (Check-out & Tính phí)")
    print("5. Thoát chương trình")
    print("="*45)
    
    try:
        choice = int(input("Chọn chức năng (1-5): ").strip())
    except ValueError:
        print("[Lỗi]: ERR-05: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue

    print("-" * 45)

    if choice == 1:
        print("[CHỨC NĂNG] - XE VÀO BÃI (CHECK-IN)")
        
        while True:
            plate = input("Nhập biển số xe: ").strip().upper()
            if plate:
                break
            print("[Lỗi]: Dữ liệu đầu vào không được để trống. Vui lòng nhập lại!")
        
        is_duplicate = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                is_duplicate = True
                break
        
        if is_duplicate:
            print("[Lỗi]: ERR-01: Xe với biển số này đã tồn tại trong bãi!")
            continue

        while True:
            try:
                v_type_code = int(input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip())
                if v_type_code in [1, 2]:
                    break
                print("[Lỗi]: ERR-02: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
            except ValueError:
                print("[Lỗi]: Sai định dạng số! Vui lòng nhập lại một số nguyên hợp lệ.")

        while True:
            try:
                entry_time = int(input("Nhập giờ vào (0-24): ").strip())
                if 0 <= entry_time <= 24:
                    break
                print("[Lỗi]: Thời gian hợp lệ phải nằm trong khoảng từ 0 đến 24 giờ!")
            except ValueError:
                print("[Lỗi]: Sai định dạng số! Vui lòng nhập lại một số nguyên hợp lệ.")

        new_vehicle = {
            "id": current_id,
            "plate": plate,
            "type": v_type_code,
            "entry_time": entry_time
        }
        
        parking_lot.append(new_vehicle)
        current_id += 1
        print(f"[Thành công]: Xe [{plate}] đã được đăng ký vào bãi.")

    elif choice == 2:
        print("[CHỨC NĂNG] - DANH SÁCH XE TRONG BÃI")
        
        if not parking_lot:
            print("[Trạng thái]: Hiện tại bãi xe trống. Không có dữ liệu hiển thị!")
        else:
            print("-" * 55)
            print(f"{'ID':<6} | {'BIỂN SỐ':<15} | {'LOẠI XE':<12} | {'GIỜ VÀO':<10}")
            print("-" * 55)
            for v in parking_lot:
                type_str = "Xe máy" if v["type"] == 1 else "Ô tô"
                print(f"{v['id']:<6} | {v['plate']:<15} | {type_str:<12} | {v['entry_time']:<10}h")
            print("-" * 55)
            print(f"Tổng số xe đang đỗ (parked): {len(parking_lot)}")

    elif choice == 3:
        print("[CHỨC NĂNG] - TÌM KIẾM XE THÔNG MINH")
        
        while True:
            search_plate = input("Nhập biển số cần tìm: ").strip().upper()
            if search_plate:
                break
            print("[Lỗi]: Dữ liệu đầu vào không được để trống. Vui lòng nhập lại!")
        
        found_vehicle = None
        for v in parking_lot:
            if v["plate"] == search_plate:
                found_vehicle = v
                break
        
        if found_vehicle:
            type_str = "Xe máy" if found_vehicle["type"] == 1 else "Ô tô"
            print("\n==> THÔNG TIN PHƯƠNG TIỆN TÌM THẤY:")
            print(f" + Mã số ID : {found_vehicle['id']}")
            print(f" + Biển số  : {found_vehicle['plate']}")
            print(f" + Loại xe  : {type_str}")
            print(f" + Giờ vào  : {found_vehicle['entry_time']}h")
        else:
            print(f"[Lỗi]: ERR-04: Không tìm thấy biển số [{search_plate}] trong hệ thống!")

    elif choice == 4:
        print("[CHỨC NĂNG] - XE RA BÃI (CHECK-OUT)")
        
        while True:
            checkout_plate = input("Nhập biển số xe ra bãi: ").strip().upper()
            if checkout_plate:
                break
            print("[Lỗi]: Dữ liệu đầu vào không được để trống. Vui lòng nhập lại!")
        
        target_index = -1
        for i, v in enumerate(parking_lot):
            if v["plate"] == checkout_plate:
                target_index = i
                break
        
        if target_index == -1:
            print(f"[Lỗi]: ERR-04: Không tìm thấy biển số [{checkout_plate}] trong hệ thống!")
            continue

        vehicle = parking_lot[target_index]
        print(f"-> Đã tìm thấy xe {vehicle['plate']} (Thời gian vào: {vehicle['entry_time']}h)")
        
        while True:
            try:
                exit_time = int(input("Nhập giờ ra (0-24): ").strip())
                if not (0 <= exit_time <= 24):
                    print("[Lỗi]: Giờ ra hợp lệ phải nằm trong khoảng từ 0 đến 24 giờ!")
                    continue
                    
                if exit_time >= vehicle["entry_time"]:
                    break
                print("[Lỗi]: ERR-03: Giờ ra phải sau hoặc bằng giờ vào!")
            except ValueError:
                print("[Lỗi]: Sai định dạng số! Vui lòng nhập lại một số nguyên hợp lệ.")

        duration = exit_time - vehicle["entry_time"]
        if duration == 0:
            duration = 1
            
        rate = PRICE_CAR if vehicle["type"] == 2 else PRICE_MOTORBIKE
        total_fee = duration * rate
        
        print("\n" + "*"*40)
        print("          HÓA ĐƠN THANH TOÁN          ")
        print("*"*40)
        print(f" Biển số xe:  {vehicle['plate']}")
        print(f" Loại xe:     {'Xe máy' if vehicle['type'] == 1 else 'Ô tô'}")
        print(f" Thời gian:   {vehicle['entry_time']}h -> {exit_time}h ({duration} tiếng)")
        print(f" Đơn giá:     {rate:,} VND / giờ")
        print(f" TỔNG PHÍ:    {total_fee:,} VND")
        print("*"*40)
        
        parking_lot.pop(target_index)
        print(f"[Thành công]: Xe [{checkout_plate}] đã thanh toán và rời bãi.")

    elif choice == 5:
        print("Hệ thống đang đóng... Hẹn gặp lại!")
        break
        
    else:
        print("[Lỗi]: ERR-05: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
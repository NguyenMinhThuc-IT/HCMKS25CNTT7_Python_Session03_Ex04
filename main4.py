print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---\n")

while True:
    # Tiếp nhận dữ liệu dưới dạng chuỗi và ép kiểu sang số nguyên
    user_input = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    quantity = int(user_input)
    
    # XỬ LÝ EDGE CASES (BẪY DỮ LIỆU): Số âm (Bẫy 2) và Số 0 (Bẫy 1)
    if quantity <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n")
        continue  # Lệnh này có thể bỏ qua vì luồng while True sẽ tự động lặp lại, 
                  # nhưng viết vào giúp code tường minh hơn.
    else:
        # Nếu số lượng > 0 (Hợp lệ hoàn toàn)
        print(f"\n[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {quantity} nhân sự mới!")
        break  # Bẻ gãy vòng lặp vô hạn và kết thúc tiến trình

print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
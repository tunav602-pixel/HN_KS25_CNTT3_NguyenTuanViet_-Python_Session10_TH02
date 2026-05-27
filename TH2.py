# Khởi tạo danh sách phát nhạc ban đầu (Có thể để trống [])
playlist = ["Shape of You", "Blinding Lights", "Perfect"]

while True:
    try:
        # GIAO DIỆN MENU CHÍNH (Khớp hoàn toàn với Ảnh 1)
        print("""
========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình
=================================================""")
        choice = int(input("Nhập lựa chọn của bạn: "))

        if choice <= 0 or choice > 5:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên từ 1 đến 5.")
            continue

        # CHỨC NĂNG 1: THÊM BÀI HÁT (Khớp giao diện Ảnh 2)
        if choice == 1:
            print("\n--- THÊM BÀI HÁT ---")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí cụ thể")
            
            try:
                sub_choice = int(input("Nhập lựa chọn: "))
                
                if sub_choice == 1:
                    song_name = input("Nhập tên bài hát: ").strip()
                    if song_name:
                        playlist.append(song_name)
                        print(f"-> Thêm thành công! Số lượng bài hát hiện tại: {len(playlist)}")
                    else:
                        print("Tên bài hát không được để trống!")
                        
                elif sub_choice == 2:
                    pos = int(input(f"Nhập vị trí muốn chèn (1 đến {len(playlist) + 1}): "))
                    index = pos - 1
                    
                    # BẪY 3: Kiểm tra vị trí hợp lệ
                    if index < 0 or index > len(playlist):
                        print("Vị trí không hợp lệ.")
                    else:
                        song_name = input("Nhập tên bài hát: ").strip()
                        if song_name:
                            playlist.insert(index, song_name)
                            print(f"-> Chèn thành công! Số lượng bài hát hiện tại: {len(playlist)}")
                        else:
                            print("Tên bài hát không được để trống!")
                else:
                    print("Lựa chọn không hợp lệ.")
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        # BẪY 1: Thao tác với danh sách trống (Áp dụng cho chức năng 2, 3, 4)
        elif choice in [2, 3, 4] and len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
            continue

        # CHỨC NĂNG 2: XEM DANH SÁCH PHÁT (Khớp giao diện Ảnh 3)
        elif choice == 2:
            print("\n--- DANH SÁCH PHÁT ---")
            for idx, song in enumerate(playlist):
                print(f"{idx + 1}. {song}")
            print(f"\nTổng số bài hát: {len(playlist)}")

        # CHỨC NĂNG 3: XÓA BÀI HÁT (Khớp giao diện Ảnh 4)
        elif choice == 3:
            print("\n--- XÓA BÀI HÁT ---")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự")
            
            try:
                sub_choice = int(input("Nhập lựa chọn: "))
                
                if sub_choice == 1:
                    del_name = input("Nhập tên bài hát muốn xóa: ").strip()
                    
                    # BẪY 2: Kiểm tra bài hát tồn tại (có phân biệt hoa thường)
                    if del_name in playlist:
                        playlist.remove(del_name)
                        print(f"Đã xóa bài hát [{del_name}] khỏi danh sách.")
                    else:
                        print("Không tìm thấy bài hát trong danh sách phát.")
                        
                elif sub_choice == 2:
                    pos = int(input(f"Nhập số thứ tự cần xóa (1 đến {len(playlist)}): "))
                    index = pos - 1
                    
                    # BẪY 3: Kiểm tra chỉ số hợp lệ khi xóa
                    if index < 0 or index >= len(playlist):
                        print("Vị trí không hợp lệ.")
                    else:
                        removed_song = playlist.pop(index)
                        print(f"Đã xóa bài hát [{removed_song}] khỏi danh sách.")
                else:
                    print("Lựa chọn không hợp lệ.")
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        # CHỨC NĂNG 4: SẮP XẾP VÀ TRÍCH XUẤT (Khớp giao diện Ảnh 5)
        elif choice == 4:
            print("\n--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---")
            print("1. Sắp xếp danh sách phát theo bảng chữ cái A-Z")
            print("2. Hiển thị 3 bài hát đầu tiên")
            
            try:
                sub_choice = int(input("Nhập lựa chọn: "))
                
                if sub_choice == 1:
                    playlist.sort()
                    print("-> Danh sách đã được sắp xếp theo thứ tự A-Z.")
                    
                elif sub_choice == 2:
                    print("\n--- 3 BÀI HÁT ĐẦU TIÊN ---")
                    # Lấy tối đa 3 bài hát đầu tiên (Sử dụng kỹ thuật List Slicing)
                    top_songs = playlist[:3]
                    for idx, song in enumerate(top_songs):
                        print(f"{idx + 1}. {song}")
                else:
                    print("Lựa chọn không hợp lệ.")
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        # CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH
        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break

    except ValueError:
        # BẪY 4: Xử lý khi nhập chữ, ký tự lạ ở Menu chính
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
song_list = []

while True:

    choose = input("""
========= MENU QUẢN LÝ DANH SÁCH PHÁT ==========
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình
================================================
Nhập lựa chọn của bạn:
""")

    if not choose.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
        continue
    choose = int(choose)
    match choose:
        case 1:

            sub_choice = input("""
--- THÊM BÀI HÁT ---
1. Thêm vào cuối danh sách
2. Chèn vào vị trí cụ thể
Nhập lựa chọn:
""")

            if not sub_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue
            sub_choice = int(sub_choice)
            song_title = input("Nhập tên bài hát: ")
            if sub_choice == 1:
                song_list.append(song_title)

                print(f"Đã thêm bài hát '{song_title}' vào cuối danh sách.")
                print(f"Số lượng bài hát hiện tại: {len(song_list)}")
            elif sub_choice == 2:

                position = input("Nhập vị trí muốn chèn: ")
                if not position.isdigit():
                    print("Vị trí không hợp lệ.")
                    continue
                position = int(position)
                if position < 1 or position > len(song_list) + 1:
                    print("Vị trí không hợp lệ.")
                    continue
                song_list.insert(position - 1, song_title)
                print(f"Đã chèn bài hát '{song_title}' vào vị trí {position}.")
                print(f"Số lượng bài hát hiện tại: {len(song_list)}")

            else:
                print("Lựa chọn không hợp lệ.")

        case 2:
            if len(song_list) == 0:
                print("Danh sách phát hiện đang trống!")
                continue
            print("--- DANH SÁCH PHÁT ---")
            for index, song in enumerate(song_list, start=1):
                print(f"{index}. {song}")
            print(f"Tổng số bài hát: {len(song_list)}")

        case 3:
            if len(song_list) == 0:
                print("Danh sách phát hiện đang trống!")
                continue
            sub_choice = input("""
--- XÓA BÀI HÁT ---
1. Xóa theo tên bài hát
2. Xóa theo số thứ tự
Nhập lựa chọn:
""")

            if not sub_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue
            sub_choice = int(sub_choice)

            if sub_choice == 1:
                song_title = input("Nhập tên bài hát cần xóa: ")
                if song_title in song_list:
                    song_list.remove(song_title)
                    print(f"Đã xóa bài hát '{song_title}' khỏi danh sách.")
                else:
                    print("Không tìm thấy bài hát trong danh sách phát.")

            elif sub_choice == 2:
                position = input("Nhập số thứ tự cần xóa: ")
                if not position.isdigit():
                    print("Vị trí không hợp lệ.")
                    continue
                position = int(position)
                if position < 1 or position > len(song_list):
                    print("Vị trí không hợp lệ.")
                    continue
                deleted_song = song_list.pop(position - 1)
                print(f"Đã xóa bài hát '{deleted_song}' khỏi danh sách.")
            else:
                print("Lựa chọn không hợp lệ.")
        case 4:
            if len(song_list) == 0:
                print("Danh sách phát hiện đang trống!")
                continue
            sub_choice = input("""
--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---
1. Sắp xếp danh sách phát theo bảng chữ cái A-Z
2. Hiển thị 3 bài hát đầu tiên
Nhập lựa chọn:
""")

            if not sub_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue
            sub_choice = int(sub_choice)
            if sub_choice == 1:
                song_list.sort()
                print("Danh sách sau khi sắp xếp:")
                for index, song in enumerate(song_list, start=1):
                    print(f"{index}. {song}")
            elif sub_choice == 2:
                print("--- 3 BÀI HÁT ĐẦU TIÊN ---")
                for index, song in enumerate(song_list[:3], start=1):
                    print(f"{index}. {song}")
            else:
                print("Lựa chọn không hợp lệ.")
        case 5:
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break
        case _:
            print("Lựa chọn không hợp lệ.")
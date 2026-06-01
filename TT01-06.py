while True:
    print(''' 
+===============================================+
|       HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK        |
+===============================================+
|   1. Nhập vào phân tích thông tin video       |
|   2. Chuẩn hóa tên tài khoản                  |
|   3. Kiểm tra tính hợp lệ của hastag          |
|   4. Tìm kiếm và thay thế từ khóa trong mô tả |
|   5. Thoát chương trình                       |
+===============================================+  
    ''')
    
    choice = input("> Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":
            input_user = input("Nhập tên tài khoản: ")
            input_video_title = input("Nhập vào tiêu đề video: ")
            input_video_description = input("Nhập vào mô tả video: ")
            input_hastag = input("Nhập hastag (cách nhau bằng dấu ' , '): ")

            user = input_user.strip()
            video_title = input_video_title.strip().title()
            video_description = input_video_description.strip()
            hastag = input_hastag.strip()

            temp_list = hastag.split(",")
            list_hastag = "".join(temp_list)

            # cách 1
            # count = 1
            # for i in range(len(video_description)):
            #     if(video_description[i] == " "):
            #         count += 1

            # cách 2: dùng count
            count_space = video_description.count(" ") + 1
            count_hastag = hastag.count(",") + 1
            
            lower_video_decscription = video_description.lower()
            upper_video_decscription = video_description.upper()

            print("\n====Kết quả====")
            print(f"Tên tài khoản: {user}")
            print(f"Tiêu đề video: {video_title}")
            print(f"Mô tả video: {video_description}")
            print(f"Độ dài mô tả: {len(video_description)}")
            print(f"Số lượng từ trong mô tả video: {count_space}")
            print(f"Danh sách hashtag: {list_hastag}")
            print(f"Số lượng hastag: {count_hastag}")
            print(f"Mô tả định dạng chữ thường: {lower_video_decscription}")
            print(f"Mô tả định dạng chữ hoa: {upper_video_decscription}")
            
        case "2":
            print(f"Tên tài khoản ban đầu: {user}")
            print(f"Tên tài khoản sau khi chuẩn hóa: @{user.lower()}")
            
        case "3":
            new_hastag = input("Nhập vào hastag mới: ")
            if(len(new_hastag) == 0):
                print("Không được rỗng!")
            elif (len(new_hastag) < 2):
                print("Không được bé hơn 2 kí tự")
            elif (not new_hastag.startswith("#")):
                print("Phải bắt đầu bằng dấu #")
            elif (new_hastag.isspace()):
                print("Không được có khoảng trắng")
            else:
                print("Hashtag hợp lệ")
                hastag = hastag + new_hastag
                print(f"Danh sách hastag mới: {hastag}")

        case '4':
            find_word = input("Nhập vào từ khóa cần tìm: ")
            replace_word = input("Nhập vào từ khóa thay thế: ")
            count = video_description.lower().count(find_word.lower())
            if(count > 0):
                video_description = video_description.replace(find_word, replace_word)
                print(f"Mô tả sau khi thay thế: {video_description}")
            print(f"Số lượng từ tìm được: {video_description.count(find_word.lower())}")
        case '5':
            print("Thoát chương trình!...")
            break
        case _:
            print("Lựa chọn không hợp lệ!")
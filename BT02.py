# Chi nhánh 1 hiển thị đúng là 83 sinh viên bởi vì biến total_student được gán = 0, nên khi vòng lặp 
# duyệt tới chi nhánh 1 và cộng dồn số lượng sinh viên vào, tức là 0 + 83 = 83, do đó Chi nhánh 1 sẽ có kết quả đúng

# Lý do chi nhánh 2 hiển thị 143 là vì biến total_student sau khi duyệt qua chi nhánh 1 thì được cộng dồn vào tức hiện total_student là 83 sinh viên và duyệt tới chi nhánh 2 
# thì cũng sẽ cộng dồn số sinh viên hiện có của chinh nhánh 2 vào biến total_student khiến kết quả dữ liệu in ra bị sai

# Lý do chi nhánh 3 hiển thị sai kết quả cũng tương tự lý do của chi nhánh 2, và lý do lớn nhất khiến dữ liệu bị sai đấy là về vị trị đặt biến
# biến total_student được đặt bên ngoài vòng lặp for khiến mỗi lần chạy vòng lặp thì biến sẽ không được reset về 0 mà lại bị cộng dồn vào khiến kết quả dữ liệu bị sai liên tiếp in ra bị sai dẫn đến kết quả in ra bị sai

# SỦA CODE:
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lượng lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count+1):
    total_students = 0
    print(f"\n-------- CHI NHÁNH {branch} --------")

    for classroom in range(1, class_count+1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
    
    print(f"Chi nhánh {branch}: {total_students} học viên")

        
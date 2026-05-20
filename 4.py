value = False
while not value :
        employees = int(input("Nhap Nhan su moi trong thang nay: "))

        if employees > 0:
                print(f"thanh cong Da gi nhan yeu cau cap phat tai san {employees} cong nhan")
                value = True
        else :
            print("Error!")       
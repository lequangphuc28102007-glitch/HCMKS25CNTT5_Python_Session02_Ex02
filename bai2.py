fullname = input("hãy nhập vào tên: ")
datebitrh = int(input("hãy nhập vào năm sinh: "))
heart_rate = int(input("hãy nhập vào nhịp tim: "))

if heart_rate > 120 :
    print("priority: RED - critical codition! immediate action required.")

elif heart_rate > 100:
    print("priority: YELLOW - abnormal. monitor closely.")

elif heart_rate < 60:
    print("priority: BLUE - bradycardia. require ultrasound.")

else:
    print("priority: GREEN - stable. please wait in the lobby.")

# code đề lỗi hiện thị là do xét nhiệm tim 100 trước 120 nên khi có nhịp tim lớn 120 thì là
# yellow chứ không phải red  
print("=================================")
print("WELCOME TO ATTENDANCE CALCULATOR:")
print("YOUR FRIEND TO HELP YOU TO MAINTAIN ATTENDANCE PERCENTAGE")
print("=================================")
total_classes = int(input("ENTER YOUR TOTAL NUMBER OF CLASSES:"))
attended_classes = int(input("ENTER NUMBER OF CLASSES YOU ATTENDED:"))
percentage=((attended_classes)/(total_classes))*100
print("YOUR CURRENT PERCENTAGE IS:",round(percentage,2),"%")
if percentage>=75:
    bunk=0
    while (attended_classes/(total_classes+bunk+1))*100>=75:
      bunk+=1
    print("YOU CAN BUNK",bunk,"CLASSES:")
else:
    need=0
    while((attended_classes+need)/(total_classes+need))*100<75:
        need+=1
    print("YOU NEED TO ATTEND:", need,"CLASSES CONTINUOUSLY")

       
    
#تمرین جلسه 6 تمرین پارکینگ
from itertools import count

parking_list=[]
while True:
    print("1) Add car")
    print("2) parking list")
    print("3) count")
    print("0) Exit")

    option = int(input("Option: "))

    print("----------------------------------")

    match option:
        case 0:
            break

        case 1:
            print("enter car information")
            name = input("Enter car name: ")
            color = input("Enter car color: ")
            plate = input("Enter plate number: ")
            parking_list.append({"name":name,"color":color,"plate":plate})

            print("Added your car")

        case 2:
            for car in parking_list:
                print(car)

        case 3:
                count = len(parking_list)
                print(count)

        case _:
            print("Invalid option")

    print("---------------------------------")


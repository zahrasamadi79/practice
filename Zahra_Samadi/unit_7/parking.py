#تمرین جلسه 7 تمرین پارکینگ

parking_list=[]
plate_list = []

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

            #بررسی می کنیم پلاک قبلا ورد نشده باشد
            if plate not in plate_list:
                car = {
                    "name" : name,
                    "color" : color,
                    "plate" : plate
                }

                parking_list.append(car)
                plate_list.append(plate)

                print("Added your car")
            else :
                print("This car is already in the parking")

        case 2:
            for car in parking_list:
                print(car)

        case 3:
                count = len(parking_list)
                print(count)

        case _:
            print("Invalid option")

    print("---------------------------------")


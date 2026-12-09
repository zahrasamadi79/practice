#تمرین جلسه 7 انتخاب واحد
lesson_list = []
total_unit = 0

valid_units=[1,2,3,5]

while True:
    print("1)Add lesson")
    print("2)Print lesson")
    print("3)sum lesson")
    print("0)Exit")


    option = int(input("Option:" ))
    print("----------------------------------")


    match option:
        case 0:
            break

        case 1:
            print("Enter lesson information")
            title = input("Title :")
            teacher = input("Teacher :")
            code = input("Code :")
            unit = input("Unit :")

            if unit in valid_units:


                if total_unit + unit <= 17:
                    lesson_list.append({
                        "title":title,
                        "teacher":teacher,
                        "code":code,
                        "unit":unit
                    })
                    total_unit += unit

                    print("lesson added :")

                else :
                    print("Invalid option")
            else :
                print("sorry, that's not an ok unit")





        case 2:
            for lesson in lesson_list:
                print(lesson)


        case 3:
            count = len(lesson_list)
            print(count)

        case _:
            print("Invalid option")


    print("-----------------------------------------")
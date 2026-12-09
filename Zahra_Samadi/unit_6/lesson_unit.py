#تمرین جلسه 6 انتخاب واحد
lesson_list = []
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

            lesson_list.append({"title":title,"teacher":teacher,"code":code,"unit":unit})

            print("Lesson added :)")

        case 2:
            for lesson in lesson_list:
                print(lesson)


        case 3:
            count = len(lesson_list)
            print(count)

        case _:
            print("Invalid option")


    print("-----------------------------------------")

from persian_tools import plate

def plate_validation(plate_code):

    # بررسی معتبر بودن پلاک
    if plate.is_valid(plate_code):
        # دریافت و برگرداندن اطلاعات پلاک
        return plate.get_info(plate_code)

    else:
        print("Plate code is not valid")
        return None


# دریافت شماره پلاک از کاربر
car_plate = input("Enter a car plate number: ")

# فراخوانی تابع و ذخیره نتیجه
result = plate_validation(car_plate)

# چاپ اطلاعات پلاک
print(result)
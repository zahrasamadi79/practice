from persian_tools import phone_number

def phone_info(mobile_number):

    # بررسی معتبر بودن شماره تلفن
    if phone_number.validate(mobile_number):
        # نمایش پیام معتبر بودن شماره
        print("Phone number is valid")
        # دریافت و برگرداندن اطلاعات اپراتور
        return phone_number.operator_data(mobile_number)

    else:
        print("Phone number is not valid")
        return None


# دریافت شماره تلفن از کاربر
phone = input("Enter Phone Number: ")

result = phone_info(phone)

# چاپ نام استان
print(result["province"])
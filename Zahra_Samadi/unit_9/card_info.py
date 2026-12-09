from persian_tools.bank import card_number


def card_info(number):

    # بررسی معتبر بودن شماره کارت
    if card_number.validate(number):
        return card_number.bank_data(number)

    else:
        print("Please enter a valid card number")
        return None


# دریافت شماره کارت از کاربر
card = input("Enter a card number: ")

# فراخوانی تابع و ذخیره نتیجه
result = card_info(card)

print(result["persian_name"])
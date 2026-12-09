from persion_tools import bill


def bill_info(bill_id, payment_id):

    # دریافت و برگرداندن اطلاعات قبض
    return bill.get_detail(bill_id, payment_id)


# دریافت شناسه قبض از کاربر
bill_code = input("Enter a bill_code: ")

# دریافت شناسه پرداخت از کاربر
payment_code = input("Enter a payment_code: ")

result = bill_info(bill_code, payment_code)

print(result["type"])
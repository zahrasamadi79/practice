from person import Person

# تعریف کلاس اصلی برای حساب بانکی
class BankAccount:

    # سازنده کلاس
    def __init__(self, account_number, balance, branch_code, owner):
        self.account_number = account_number
        self.balance = balance
        self.branch_code = branch_code
        self.owner = owner


    def show_info(self):
        print(self.account_number, self.balance, self.branch_code, self.owner)

    def withdraw(self):
        print("برداشت انجام شد", self.account_number)

    def deposit(self):
        print("واریز انجام شد", self.balance)


# تعریف کلاس چک که از حساب بانکی ارث‌بری می‌کند
class Check(BankAccount):

    # سازنده کلاس چک
    def __init__(self, first_number, last_number, account_number, balance, branch_code, owner):
        self.first_number = first_number
        self.last_number = last_number

        # ارسال اطلاعات حساب به کلاس والد
        super().__init__(account_number, balance, branch_code, owner)


#  کلاس کارت که از حساب بانکی ارث‌بری می‌کند
class BankCard(BankAccount):


    def __init__(self, card_number, account_number, balance, branch_code, owner):
        self.card_number = card_number


        super().__init__(account_number, balance, branch_code, owner)


# تعریف کلاس حساب پس‌انداز که از حساب بانکی ارث‌بری می‌کند
class SavingAccount(BankAccount):

    # سازنده کلاس حساب پس‌انداز
    def __init__(self, interest_rate, account_number, balance, branch_code, owner):
        self.interest_rate = interest_rate

        # ارسال اطلاعات حساب به کلاس والد
        super().__init__(account_number, balance, branch_code, owner)


bank_card = BankCard(
    "6219861916021535",
    "1254",
    "2500",
    "147",
    "Mohsen Amiri"
)

print(bank_card.__dict__)
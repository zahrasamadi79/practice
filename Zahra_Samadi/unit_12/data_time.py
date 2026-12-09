from datetime import time
from persiantools.jdatetime import JalaliDate


# شماره ماه‌های تقویم شمسی
jalali_months = {
    "فروردین": 1, "اردیبهشت": 2, "خرداد": 3, "تیر": 4,
    "مرداد": 5, "شهریور": 6, "مهر": 7, "آبان": 8,
    "آذر": 9, "دی": 10, "بهمن": 11, "اسفند": 12,
}


# لیست برنامه‌های رویداد به صورت متنی
event_list = [
    "برگزاری شنبه - 1405 آبان 2 شنبه 09:30 تا 11:30",
    "برگزاری دوشنبه - 1405 آبان 4 دوشنبه 14:00 تا 16:00",
    "برگزاری چهارشنبه - 1405 آبان 6 چهارشنبه 10:00 تا 13:00",
    "برگزاری پنجشنبه - 1405 آبان 7 پنجشنبه 15:30 تا 17:00",
    "برگزاری یکشنبه - 1405 آبان 10 یکشنبه 08:30 تا 10:30",
]


# تبدیل اطلاعات متنی هر رویداد به تاریخ و ساعت قابل استفاده
event_data = list(map(
    lambda item: {
        "date": JalaliDate(
            int(item.split()[3]),
            jalali_months[item.split()[4]],
            int(item.split()[5]),
        ).to_gregorian(),

        "start_time": time(
            *map(int, item.split()[7].split(":"))
        ),

        "finish_time": time(
            *map(int, item.split()[9].split(":"))
        ),
    },
    event_list
))


# نمایش اطلاعات تبدیل شده هر رویداد
for event in event_data:
    print(
        "{'date': date(%d, %d, %d), 'start_time': time(%d, %d), 'finish_time': time(%d, %d)}"
        % (
            event["date"].year,
            event["date"].month,
            event["date"].day,
            event["start_time"].hour,
            event["start_time"].minute,
            event["finish_time"].hour,
            event["finish_time"].minute,
        )
    )
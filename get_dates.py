from datetime import *

def get_all_dates_to_date_limit():
    now = datetime.now()
    all_dates = []
    now_date = now.date()
    date_limit=datetime(2026, 2, 28).date()
    year = now.year
    while now_date != date_limit:
        all_dates.append(str(now_date))
        now_date += timedelta(days=1)
    return all_dates

# print(get_all_dates_to_date_limit())

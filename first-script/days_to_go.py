from datetime import date, datetime


target_text = input("Enter a date (YYYY-MM-DD): ")

try:
    target_date = datetime.strptime(target_text, "%Y-%m-%d").date()
except ValueError:
    print("Invalid date. Please use YYYY-MM-DD.")
else:
    days_to_go = (target_date - date.today()).days
    print(days_to_go)

from datetime import datetime

def calculate_age(birth_date):
    today = datetime.today()
    years = today.year - birth_date.year
    months = today.month - birth_date.month
    days = today.day - birth_date.day

    if days < 0:
        months -= 1
        days += (birth_date.replace(month=birth_date.month % 12 + 1, day=1) - birth_date.replace(day=1)).days

    if months < 0:
        years -= 1
        months += 12

    return years, months, days

def main():
    print("Enter your birth date (YYYY-MM-DD): ")
    birth_date_str = input()
    try:
        birth_date = datetime.strptime(birth_date_str, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please enter date as YYYY-MM-DD.")
        return

    years, months, days = calculate_age(birth_date)
    print(f"Your age is: {years} years, {months} months, and {days} days.")

if __name__ == "__main__":
    main()


from datetime import datetime

try:
    
    birth_input = input("Enter your birth date (mm/dd/yyyy): ")

    birth_date = datetime.strptime(birth_input, "%m/%d/%Y")

    today = datetime.today()

    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    european_format = birth_date.strftime("%d/%m/%Y")

    print("\nValid Date Entered!")
    print(f"Your Age: {age} years")
    print(f"Birth Date (European Format): {european_format}")

except ValueError:
    print("\nInvalid date format or invalid date!")
    print("Please enter date in mm/dd/yyyy format (example: 08/15/2002)")

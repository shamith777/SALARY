import sys

def calculate_bonus(salary):
    bonus_rate = 0.10  
    bonus_amount = salary * bonus_rate
    total_salary = salary + bonus_amount
    return bonus_amount, total_salary

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python salary_calculator.py <salary>")
        sys.exit(1)

    try:
        employee_salary = float(sys.argv[1])
        bonus, total = calculate_bonus(employee_salary)

        print(f"Original Salary: ${employee_salary:,.2f}")
        print(f"Bonus Amount (10%): ${bonus:,.2f}")
        print(f"Total Salary: ${total:,.2f}")

    except ValueError:
        print("Invalid salary input. Please enter a numeric value.")
        sys.exit(1)

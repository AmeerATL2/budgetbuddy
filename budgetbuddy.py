name = "Ameer"
weekly_income = 180.50
rent = 0.0 
groceries = 35.75        
transportation = 20.00
is_student = False     

total_expenses = rent + groceries + transportation

money_left = weekly_income - total_expenses

print(f"Hello, {name}\n weekly income; {weekly_income}\n total expenses; {total_expenses}\n money_left; {money_left}\n ")

name = input(" name: ")
weekly_income = float(input("Enter weekly income: "))
rent = float(input("Enter rent: "))
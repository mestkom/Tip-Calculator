# print ("Welcome to the Tip Calculator!")
# bill = input ("What was the total bill? $")
# bill_as_float = float(bill)

# tip_percentage = input("What percentage tip would you like to give? 10, 12, or 15? (press Enter to skip): ")or 0

# tip_percentage_as_int = int(tip_percentage)
# tip_amount = 12 / 100
# total_bill = tip_amount * bill_as_float
# final_bill = bill_as_float + total_bill

# number_of_people = input("How many people to split the bill? ")
# number_of_people_as_int = int(number_of_people)
# total_per_person = final_bill / number_of_people_as_int
# round_amount = round(total_per_person, 2)
# print(f"Each person should pay: ${round_amount}")


print("Welcome to the Tip Calculator!")
bill = float( input ("What was the total bill? $") )

number_of_people = int( input ("How many people to split the bill? ") )

total_bill = bill / number_of_people
round_amount = round(total_bill)
print(f"Each person should pay: ${round_amount}")
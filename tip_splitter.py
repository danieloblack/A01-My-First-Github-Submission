'''
Daniel Black
IS 303 - A01

Inputs:
Restaurant name
Bill amount
Tip percentage
Number of people

Processes:
Total with tip = bill * (1 + tip%/100); per person = total / people

Outputs:
Prints the restaurant name, total bill with tip, and amount each person should pay
Shows the friends what they need to pay.

'''
#INPUTS
restaurant_name = input("Please enter the restaurant name: ")
bill_amount = float(input("Please enter the bill amount: "))
tip_percentage = float(input("Please enter the tip percentage: "))
number_of_people = int(input("Please enter the number of people: "))    

#PROCESS
total_with_tip = bill_amount * (1 + tip_percentage / 100)
per_person = total_with_tip / number_of_people

#OUTPUTS
print(f"Restaurant: {restaurant_name}")
print(f"Total bill with tip: ${total_with_tip:.2f}")
print(f"Each person should pay: ${per_person:.2f}")     


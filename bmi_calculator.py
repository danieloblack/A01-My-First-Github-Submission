'''
Daniel Black
IS 303 - A01

Inputs:
Name
Height in inches
Weight in pounds

Processes:
Calculate BMI using the formula:  (weight / height ** 2) * 703
BMI calculator is body max index calculator, it is a measure of body fat based on height and weight.
Makes height and weights floats to allow for decimal points

Outputs:
Prints the name and BMI to the user
Prints height and weight to the user

'''
#INPUTS
name = input("Please enter your name: ")
height_inches = float(input("Please enter your height in inches: "))
weight_pounds = float(input("Please enter your weight in pounds: "))

#PROCESS
bmi = (weight_pounds / (height_inches ** 2)) * 703

#OUTPUTS
print(f"{name}, your BMI is: {bmi:.1f}")
print(f"Your height is: {height_inches} inches")
print(f"Your weight is: {weight_pounds} pounds")

# Write a program that takes your name as input and prints a personalized greeting along with a calculation of your birth year.
while True:
    try:
        age = int(input("What is your age? "))
        break   
    except ValueError:
        print("Nigga just type your age in numbers yo, ")

current_year = 2025
birth_year = current_year - age
print(f"Your Birth Year is {birth_year}.")
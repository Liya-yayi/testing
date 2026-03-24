try:
     num = int(input("Enter a number: ")) # If input is non-numeric, ValueError occurs
     result = 10 / num # ZeroDivisionError if num = 0
except ValueError:
     print("Invalid input! Please enter a number.")
except ZeroDivisionError:
     print("You cannot divide by zero.")




# ### 🧮 15. **Mini Calculator (with functions)**

# Perform addition, subtraction, multiplication, and division until the user chooses exit.

# *(Concepts: Functions, Loops, Input)*

# ---

# Would you like me to pick **5 of the best** from this list and show you **step-by-step solutions (with logic + code)** for practice?

num1 = int(input("enter your first value "))
num2 = int(input("enter your second value "))
print("whats you wants")
print("press 1 for addition")
print("press 2 for subtraction")
print("press 3 for multiplication")
print("press 4 for division")
print("press 5 for exits")
user_num = int(input("enter your number: "))


if user_num ==1:
    numSum = num1+num2
    print(f"addition of numbers is {numSum}")
elif user_num ==2:
    numSub = num1-num2
    print(f"subtraction of numbers is {numSub}")
elif user_num ==3:
    numMuli = num1*num2
    print(f"multiplication of numbers is {numMuli}")
elif user_num ==4:
    numDiv = num1/num2
    print(f"Division of numbers is {numDiv}")
elif user_num ==5:
    print("Exits, Thanks for coming")
else:
    print("you enter wrong number")

    


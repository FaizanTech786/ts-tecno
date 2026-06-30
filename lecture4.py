# x = 8
# y = 12
# print(pow(x, y))
# r = 7.3
# print(round(r))

# username="FAIZAN"
# print(username.lower())
# print(username.upper())
# print(username.capitalize())
# print(username.upper().isupper())
# print(len(username))
# print(username.replace("FAIZAN", "FAIZAN KHAN"))
# print(username.split("A"))
# print(username.find("Z"))
# print(username.index("Z"))
# print(username.isalnum())
# print(username.isalpha())
# print(username.isdigit())
# print(username.islower())

# username=6
# expected_value=username+6
# print(expected_value)
# input("Enter your name: ")
# username=input("Enter your name: ")
# print("Hello " + username + " Welcome to the world of Python")


# x=int(input("Enter first number: "))
# y=int(input("Enter your second name: "))
# print("Sum of two numbers is: ",(x+y))

users=("Hello world")
print(users)

# username=(user)
# user=input(int()"Enter your name:")
# user=input(str()"Enter your account number:Current/Saving")
# user=input(int()"Enter your amount:")
# user=input(str()"Do you want recipt: yes/no")
# print(username"Here's your recipt")
# print("Thanks")

username = input("Enter your name: ")
account_type = input("Enter your account type (Current/Saving): ")
amount = float(input("Enter your amount: "))
receipt_choice = input("Do you want a receipt? (yes/no): ")
print(f"Hello {username}, here's your receipt:")
print(f"Account Type: {account_type}")
print(f"Amount: {amount}")
if receipt_choice.lower() == "yes":
    print("Receipt generated.")
print("Thanks for using our service!")
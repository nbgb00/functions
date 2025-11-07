###Q1
amount_spent = int(input("How much have you spent?"))

def calculate_final_price(amount_spent):
    if amount_spent < 100:
        amount_spent = amount_spent
        print(f"Your new price is: {amount_spent}")
    elif 100 < amount_spent > 500:
        amount_spent = amount_spent - (amount_spent/10)
        print(f"Your new price is: {amount_spent}")
    else:
        amount_spent = amount_spent - (amount_spent/20)
        print(f"Your new price is: {amount_spent}")


print(calculate_final_price(amount_spent))



###Q2
#a)


#b)




###Q3
password = input("Enter password: ")

def validate_password(password):
    if len(password) > 8:
        for i in password:
            if i == 0 or 1 or 2 or 3 or 4 or 5 or 6 or 7 or 8 or 9:
                print("Valid password")
            else:
                print("Invalid password")
    else:
        print("Invalid password")

print(validate_password(password))



###Q4




###Q5
withdrawl = int(input("Enter a withdrawl from $1 to $5000: "))

def withdraw(withdrawl):
    if withdrawl % 10 == 0:
        if withdrawl < 5000:
            remaining_balance = 5000 - withdrawl
            print(f"Remaining balance: {remaining_balance}")
        else:
            print("Invalid amount, insufficient funds")
    else:
        print("Invalid amount, must be a multiple of 10")

print(withdraw(withdrawl))
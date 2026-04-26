import utils

def deposit_money():
    amount = int(input("Enter amount to deposit: "))

    if amount > 0:  # -ve amount not valid
        utils.balance += amount  # adds money to real balance
        utils.transactions.append(f"Deposited ₹{amount}")  # save history
        print(f"{amount} deposited successfully")
    else:
        print("Invalid amount")
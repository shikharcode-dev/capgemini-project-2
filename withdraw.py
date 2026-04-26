import utils

def withdraw_money():
    amount = int(input("Enter amount to withdraw: "))

    if amount <= 0:
        print("Invalid amount")  # -ve not valid
    
    elif amount > utils.balance:
        print("Insufficient balance")  # if no money
    
    else:
        utils.balance -= amount  # subtract from real balance
        utils.transactions.append(f"Withdraw ₹{amount}")  # save history
        print(f"{amount} withdrawn successfully")
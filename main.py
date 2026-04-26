from deposit import deposit_money
from withdraw import withdraw_money
from statement import show_statement
#from utils import balance # this will create an error This copies the value of balance at import time
import utils # it shown live data of balance

def atm():
    while True:
        print("\n========= ATM Menu =========")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Statement")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                # print(f"Current Balance: {balance}") now this for "from utils import balance"
                print(f"Current Balance: {utils.balance}")
                
            elif choice == 2:
                deposit_money()

            elif choice == 3:
                withdraw_money()

            elif choice == 4:
                show_statement()

            elif choice == 5:
                print("Thank you for using ATM")
                break

            else:
                print("Invalid choice")

        except ValueError:
            print("Please enter a valid number")

atm()
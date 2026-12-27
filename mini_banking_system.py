listed_accounts ={}#Store the created accounts
saved_accounts =set() #pehle se saved account numbers ko store krega

def save_account(acct_num):
    with open("accounts.txt","a") as file:#ye ek nye text file create krega aur usme new user k account no append krega 
        file.write(acct_num + "\n")
        saved_accounts.add(acct_num)

def load_accounts():#pehle account no ko read krega text files
    file = open("accounts.txt", "a")
    file.close()

    file = open("accounts.txt", "r")#

    for line in file:
        acct_num = line.strip()

        if acct_num:
            saved_accounts.add(acct_num)
    file.close()

def create_account():
    cust_name =input("Enter your name: ")
    acct_num =input("Enter account number: ")

    if acct_num in listed_accounts or acct_num in saved_accounts:
            print("Account already exist")
            return
    elif not acct_num.isdigit():
            print("Invalid Account No")
            return
           
    pin =input("Enter four digit PIN:")
    if (len(pin)!= 4 or not pin.isdigit()):
        print("Invalid PIN")
        return

    listed_accounts[acct_num] = {
        "name":cust_name,
        "pin":pin,
        "balance":0,
        "history":[]
    }

    save_account(acct_num)
    print("\nAccount created successfully")##yha tk create account function chlega aur ye save bhi karega if u entered new account no

def main_menu():
    while True:
        print("\n==== WELCOME TO OUR MINI BANKING SYSTEM ====")
        print("\n1. => Create Account")
        print("2. => Login")
        print("3. => Exit")

        choice =input("Enter your choice: ")
        if choice =="1": 
            create_account()
        elif choice =="2":
            login()
        elif choice =="3":
            print("\nThank you for using our MINI BANKING SYSTEM")
            break
        else:
            print("Invalid choice , please try again.")

def banking_menu(acct_num):
     while True:
        print("\n=== Banking Menu ===")
        print("\n1. Deposit money")
        print("2. Withdraw money")
        print("3. Check balance")
        print("4. Transaction history")
        print("5. logout")
        choice = input("Enter your choice: ")
        if choice == "1":
             amount=float(input("Enter amount to deposit:"))
             if amount <= 0:
                print("Invalid amount.Please enter a positive value.")
             else:
                 listed_accounts[acct_num]["balance"] =listed_accounts[acct_num]["balance"]+amount
                 listed_accounts[acct_num]["history"].append(f"Deposited: {amount}")
                 print(f"Successfully deposited {amount}. New balance: {listed_accounts[acct_num]['balance']}")
        elif choice == "2":
             amount=float(input("Enter amount to withdraw:"))
             if amount <= 0:
                 print("Invalid amount.Please enter a positive value.")
             elif amount > listed_accounts[acct_num]["balance"]:
                 print("Insufficient balance.")
             else:
                 listed_accounts[acct_num]["balance"] =listed_accounts[acct_num]["balance"]-amount
                 listed_accounts[acct_num]["history"].append(f"Withdrew: {amount}")
                 print(f"Successfully withdrew {amount}. New balance: {listed_accounts[acct_num]['balance']}")
        elif choice == "3":
                print(f"Current balance: {listed_accounts[acct_num]['balance']}")
        elif choice == "4":
                print("Transaction history:")
                for transaction in listed_accounts[acct_num]["history"]:
                  print(transaction)
        elif choice == "5":
                print("Logging out")
                break
        else:
             print("Invalid choice. Please try again.")

def login():
    acct_num = input("Enter account number: ")

    if acct_num not in listed_accounts:
        print("Account does not exist")
        return

    pin = input("Enter your PIN: ")
    if pin == listed_accounts[acct_num]["pin"]:
        print("Login Successful")
        print("Welcome",listed_accounts[acct_num]["name"])
        banking_menu(acct_num)
    else:
        print("Incorrect PIN")

load_accounts()
main_menu()
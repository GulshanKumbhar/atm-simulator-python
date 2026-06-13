print("===== Welcome to ATM =====")

balance = int(input("Enter your starting balance: "))

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print(f"Your current balance is: ₹{balance}")

    elif choice == "2":
        deposit = int(input("Enter amount to deposit: ₹"))

        if deposit > 0:
            balance += deposit
            print(f"₹{deposit} deposited successfully!")

    elif choice == "3":
        withdraw = int(input("Enter amount to withdraw: ₹"))

        if withdraw <= balance:
            balance -= withdraw
            print(f"₹{withdraw} withdrawn successfully!")
        else:
            print("Insufficient balance!")

    elif choice == "4":
        print("Thank you for using ATM Simulator!")
        break

    else:
        print("Invalid choice! Please select between 1 to 4.")
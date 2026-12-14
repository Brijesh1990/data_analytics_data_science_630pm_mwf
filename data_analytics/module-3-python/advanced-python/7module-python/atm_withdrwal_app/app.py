
balance = 10000
pin = "1234"

print("==============================")
print("       WELCOME TO ATM")
print("==============================")

entered_pin = input("Enter your ATM PIN: ")

if entered_pin == pin:

    while True:
        print("\n====== ATM MENU ======")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Your Balance is:", balance)

        elif choice == "2":
            amount = int(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Invalid amount!")

            elif amount > balance:
                print("Insufficient Balance!")

            else:
                # balance -= amount
                balance=balance-amount
                print("Withdrawal Successful!")
                print("Remaining Balance:", balance)

        elif choice == "3":
            amount = int(input("Enter deposit amount: "))

            if amount <= 0:
                print("Invalid amount!")

            else:
                balance += amount
                print("Deposit Successful!")
                print("Updated Balance:", balance)

        elif choice == "4":
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice! Try again.")

else:
    print("Incorrect PIN!")
    print("Access Denied!")

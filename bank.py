# 🏦 Interactive Bank Balance Program

def show_balance(balance):
    print(f"\n💰 Current Balance: ₹{balance:.2f}")

def deposit(balance):
    while True:
        try:
            amount = float(input("Enter deposit amount (₹): "))
            if amount < 0:
                print("Deposit amount cannot be negative. Try again.")
                continue
            balance += amount
            print(f"✅ ₹{amount:.2f} deposited successfully.")
            return balance
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def main():
    print("🏦 Welcome to Your Bank Account")

    # Initial balance setup
    while True:
        try:
            balance = float(input("Enter your initial balance (₹): "))
            if balance < 0:
                print("Initial balance cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

    # Main loop
    while True:
        print("\n🔘 Choose an option:")
        print("1. Show Balance")
        print("2. Deposit Money")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance = deposit(balance)
            show_balance(balance)
        elif choice == '3':
            print("👋 Thank you for using the Bank Balance Program!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

# Run the program
main()

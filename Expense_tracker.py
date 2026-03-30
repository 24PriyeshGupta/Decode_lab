def run_expense_monitor():
    
    wallet_balance = 0.0
    transaction_history = []

    
    print("Enter your expenses (Type 'exit' to calculate total)")

    while True:
        user_input = input("Enter amount spent: ").strip().lower()

        if user_input == 'exit':
            break

        try:
            
            current_entry = float(user_input)
            
          
            wallet_balance += current_entry
            
            transaction_history.append(current_entry)
            print(f"Added: ${current_entry:.2f} | Current Subtotal: ${wallet_balance:.2f}")
            
        except ValueError:
            print("Invalid input. Please enter a numerical value or 'exit'.")

    print("\n" + "="*30)
    print(f"FINAL TOTAL EXPENDITURE: ${wallet_balance:.2f}")
    print(f"TOTAL TRANSACTIONS: {len(transaction_history)}")
    print("="*30)

if __name__ == "__main__":
    run_expense_monitor()
    
balance = 0.0


def show_menu():
    print('welcome to the bank')
    print('1.deposit to the bank')
    print('2.withdraw money')
    print('3.let me see my balance')
    print('4.apply for loan')
    print('5. exit bank '
          ''
          '')


def calculate_interest(balance, rate, days):
    time = days / 365
    interest = balance * rate * time
    tax = interest*tax_rate
    net = interest - tax
    return interest, tax, net


while True:
    show_menu()
    choice = int(input('1-5: '))

    if choice == 1:
        amount = int(input('how much money to deposit?: '))
        balance += amount
        old = balance - amount

        print(f'''you have succesfully deposited.
                
              Receipt.
              previous balance: {old}
              deposited:{amount}
              _______________________
              new balance:{balance}
              
              ''')
    elif choice == 2:
        amount = int(input('amount to withdraw?: '))
        if amount <= balance:
            balance -= amount
            old = balance + amount
            print(f''' You have succesfully withdrawed.
              
                  
              Receipt.
              previous balance: {old}
              withdrawed :{amount}
              _______________________
              new balance:{balance}

                ''')
    elif choice == 3:
        print(f'''Your current balance in this bank is.
                  
                  curent balance: {balance:.2f}             ''')
    elif choice == 4:

        annual_rate = float(input('annual rate?: ')) / 100
        tax_rate = float(input('tax rate?: '))/100
        term_days = float(input('how long in days: '))

        interest, tax, net = calculate_interest(
            balance, annual_rate, term_days)
        balance += net
        print(f"\n Applying 30-day interest at 12% annual rate...")
        print(f"Gross Interest: ₱{interest:.2f}")
        print(f"Withholding Tax (10%): ₱{tax:.2f}")
        print(f"Net Interest Added: ₱{net:.2f}")
        print(f" New Balance: ₱{balance:.2f}")

    elif choice == 5:
        print("Exiting Bank. Goodbye!")
        break

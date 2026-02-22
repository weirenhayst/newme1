

def vending_machine():
    print('1.apple 10phs')
    print('2.banana 15phs')
    print('3.orange 13phs')
    print('4.grape 12phs')


while True:
    vending_machine()
    machine = int(input('1-4: '))

    if machine == 1:
        money = int(input("enter payment: "))
        result = ("Here is your apple" if money >=
                  10 else "Not enough money, please insert more coins")
        print(result)
    elif machine == 2:
        money = int(input("enter payment: "))
        result = ('here is your banana' if money >=
                  15 else 'Not enough money, please insert more coins')
        print(result)

    elif machine == 3:
        money = int(input("enter payment: "))
        result = ('Here is your orange' if money >=
                  13 else 'Not enough money, please insert more coins')
        print(result)

    elif machine == 4:
        money = int(input("enter payment: "))
        result = ('Here is your grape' if money >=
                  12 else 'Not enough money, please insert more coins')
        print(result)
    else:
        print("Invalid selection, please try again")
        break

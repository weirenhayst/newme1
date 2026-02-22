

foods = []
prices = []

print('''
==========================
      <Food in store>
      Banana= 5 pesos
      apple = 8 pesos
      orange= 10 pesos
      grape= 12 pesos
==========================
            ''')
while True:
    print('''   
======================================
      Buy==Buy food
      view==views what you wanna buy   
      q == to quit
======================================
      ''')
    choice = input("what do you want?: ").lower()

    if choice == 'buy':
        while True:
            print('''
    ==========================
        <Food in store>
        Banana= 5 pesos
        apple = 8 pesos
        orange= 10 pesos
        grape= 12 pesos
    ==========================
                ''')
            food = input('enter the food you wanna buy. q to quit: ').lower()

            if food == 'q':
                break
            price = int(input('enter the price of the  selected food: '))

            foods.append(food)
            prices.append(price)
    elif choice == 'view':
        for i in range(len(foods)):
            print(f'{foods[i]}:{prices[i]}')
    elif choice == 'q':
        break

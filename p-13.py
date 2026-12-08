"""
#while-loop-practice-number-1:
while True:
    m = int(input("Enter a number: "))
    if m % 15 == 0:
        print('fizzbuzz-15')
    elif m % 5 == 0:
        print("buzz-5")
    elif m % 3 == 0:
        print("fizz-3")
"""
"""
#number-2:
while True:
    name = input('Enter your name: ')
    book = input('your favourite book: ')
    print(f"{name} loves reading {book}")
"""
"""
#number-3:
purchased_items = []
shoping_cart = ['milk','bread','egg','apple']
for s in shoping_cart:
    purchased_items.append(s)
    print(f"purchasing item: {s}")
"""
#number-4:
user = ['admin','mike','sara']
while True:
    for u in user:
        m = input("Enter username: ")
        if m == u:
            print(f"welcome {m.title()}")
        elif m == 'q':
            break
        else:
            print("username not found")
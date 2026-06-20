
value = int(input("Ente number: "))
while True:
    choise = input("Enter your choise (=, +, -, /, *: ) ")
    if choise == "=":
        print(f"Total: {value}")
        break
    num = int(input("Enter number: "))

    if choise == "+":
        value += num
    elif choise == "-":
        value -= num
    elif choise == "/":
        if num == 0:
            print("Cannot divid by zero:")
            continue
        value /= num
    elif choise == "*":
        value *= num
    else:
        print("Invalid choise\nTry agin")
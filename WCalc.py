print("====================")
print("Welcome in WCalc, a word calculator")
print("====================")

def plus():
    a = input("Enter word part 1: ")
    b = input("Enter word part 2: ")

    if a == "six":
        if b == "seven":
            print("Error occured!")
    else:
        print(a + b)

plus()
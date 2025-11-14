import random

# angka awal (sebelum main)
x = random.randint(1, 10)
y = random.randint(1, 10)

while True:
    print("1. Main")
    print("2. Quit")
    cois = int(input("= "))

    if cois == 1:

        print("--Level--")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")
        print("4. Extreme")
        level = int(input("= "))

        # ganti angkakk
        x = random.randint(1, 20)
        y = random.randint(1, 20)

        # -- EASY --
        if level == 1:
            print("Level EASY")
            print(x, "+", y)
            ans = int(input("= "))
            if ans == x + y:
                print("Yepp betull!! Jawabannyaa :", x + y)
            else:
                print("iihh salaah! Harusnyaa tuh :", x + y)

        # -- MEDIUM --
        elif level == 2:
            print("Level MEDIUM")
            print(x, "-", y)
            ans = int(input("= "))
            if ans == x - y:
                print("Yepp betull!! Jawabannyaa :", x - y)
            else:
                print("iihh salaah! Harusnyaa tuh :", x - y)

        # -- HARD --
        elif level == 3:
            print("Level HARD")
            print(x, "*", y)
            ans = int(input("= "))
            if ans == x * y:
                print("Yeeyy betull! Jawabannyaa :", x * y)
            else:
                print("Nopee, salaah! Harusnyaa tuh :", x * y)

        # -- EXTREME --
        elif level == 4:
            print("Level EXTREME")
            op = random.choice(["+", "-", "*", "//"])
            print(x, op, y)

            if op == "+":
                correct = x + y
            elif op == "-":
                correct = x - y
            elif op == "*":
                correct = x * y
            else:
                y = y if y != 0 else 1
                correct = x // y

            ans = int(input("= "))
            if ans == correct:
                print("Yepp betull! Jawabannyaa :", correct)
            else:
                print("Noo, salaah! Harusnyaa tuh :", correct)

        print("------------------------")

    elif cois == 2:
        print("Thanks for playing!")
        break

    else:
        print("Pilihan tidak ada!")
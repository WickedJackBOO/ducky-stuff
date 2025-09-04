fileName = input("file name: ")
digits = int(input("digits: "))
delay = int(input("delay: "))

with open(f"{fileName}.txt", "w") as f:
    f.write(f"DEFAULTDELAY {delay}\n")
    for i in range(10**digits):
        print(i)
        combo = str(i).zfill(digits)
        f.write(f"STRING {combo}\n")


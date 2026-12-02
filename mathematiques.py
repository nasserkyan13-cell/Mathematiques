import random
try:
    f = open("points.txt")
    total = int(f.read())
    f.close()
except:
    total = 0
print("Mathematiques")
print("♫ 56 ♫")
print(total)
hearts = ""
p = 0
for i in range(5):
    if total < 100:
        a = random.randint(2, 5)
        b = random.randint(2, 5)
        c = a * b
        print(a)
        print("x")
        print(b)
    elif total < 300:
        a = random.randint(3, 9)
        b = random.randint(3, 9)
        c = a * b
        print(a)
        print("x")
        print(b)
    else:
        t = random.randint(1, 3)
        if t == 1:
            a = random.randint(6, 12)
            b = random.randint(6, 12)
            c = a * b
            print(a)
            print("x")
            print(b)
        elif t == 2:
            a = random.randint(10, 50)
            b = random.randint(10, 50)
            c = a + b
            print(a)
            print("+")
            print(b)
        else:
            b = random.randint(2, 9)
            c = random.randint(2, 9)
            a = b * c
            print(a)
            print("/")
            print(b)
    ans = int(input("Answer: "))
    if ans == c:
        print("Good")
        print("❤️")
        print("♫ Bravo ♫")
        hearts = hearts + "❤️"
        p = p + 1
    else:
        print("No")
        print(c)
    print(hearts)
total = total + p
f = open("points.txt", "w")
f.write(str(total))
f.close()
print("Total")
print(total)
print(hearts)
print("♫ 56 ♫")import random
try:
    f = open("points.txt")
    total = int(f.read())
    f.close()
except:
    total = 0
print("Mathematiques")
print("♫ 56 ♫")
print(total)
hearts = ""
p = 0
for i in range(5):
    if total < 100:
        a = random.randint(2, 5)
        b = random.randint(2, 5)
        c = a * b
        print(a)
        print("x")
        print(b)
    elif total < 300:
        a = random.randint(3, 9)
        b = random.randint(3, 9)
        c = a * b
        print(a)
        print("x")
        print(b)
    else:
        t = random.randint(1, 3)
        if t == 1:
            a = random.randint(6, 12)
            b = random.randint(6, 12)
            c = a * b
            print(a)
            print("x")
            print(b)
        elif t == 2:
            a = random.randint(10, 50)
            b = random.randint(10, 50)
            c = a + b
            print(a)
            print("+")
            print(b)
        else:
            b = random.randint(2, 9)
            c = random.randint(2, 9)
            a = b * c
            print(a)
            print("/")
            print(b)
    ans = int(input("Answer: "))
    if ans == c:
        print("Good")
        print("❤️")
        print("♫ Bravo ♫")
        hearts = hearts + "❤️"
        p = p + 1
    else:
        print("No")
        print(c)
    print(hearts)
total = total + p
f = open("points.txt", "w")
f.write(str(total))
f.close()
print("Total")
print(total)
print(hearts)
print("♫ 56 ♫")

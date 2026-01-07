n = int(input("Enter number of elements: "))
s = set()

for i in range(n):
    ch = input("Enter element: ")
    s.add(ch)

# i) Display set elements
print("\nSet elements:", s)

# ii) Length of set
print("Length of set:", len(s))

# iii) Count digits, lowercase, uppercase
digit = lower = upper = 0

for ch in s:
    if ch.isdigit():
        digit += 1
    elif ch.islower():
        lower += 1
    elif ch.isupper():
        upper += 1

print("Digits:", digit)
print("Lowercase letters:", lower)
print("Uppercase letters:", upper)

a = 25 + 12 - 13 * 3 / 1.5 % 5
b = 17 * 3 % 4 - 19
c = a + 77 / 48 % b

print("a =", a)
print(f"b = {b}")
print("c = {}".format(c))

print()
print('*' * 15)

if a > b:
    print("a is bigger than b.")
elif a < b:
    print("a is smaller than b.")
# elif a >= b:
#     print("a is bigger than or equal to b.")
# elif a <= b:
#     print("a is smaller than or equal to b.")
else:   # elif a == b:
    print("a is equal to b.")

print('*' * 15)

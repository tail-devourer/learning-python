from math import sqrt

n = int(input("Enter the number of elements: "))

ar = []
for i in range(n):
    ar.append(
        float(input(f"Enter a[{i}]: "))
    )

mean = sum(ar) / n

variance = 0

for i in ar:
    variance += (i - mean) ** 2

variance /= n
std_deviation = sqrt(variance)

ar.sort()

if n % 2 == 0:
    median = (ar[n // 2] + ar[(n // 2) - 1]) / 2
else:
    median = ar[n // 2]

print("Lowest Value =", min(ar))
print("Highest Value =", max(ar))
print("Mean =", mean)
print("Median = ", median)
print("Variance =", variance)
print("Standard Deviation =", std_deviation)

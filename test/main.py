start = 1
end = 5
index = 1
max = 1  # to store factorial

# find factorial
while index <= end:
    max = max * index
    index = index + 1

print("Factorial of", end, "is", max)



even_list = []
odd_list = []

num = int(input("Enter a number (0 to exit): "))

while num != 0:

    if num % 2 == 0:
        even_list.append(num)
    else:
        odd_list.append(num)

    num = int(input("Enter a number (0 to exit): "))

print("Even numbers:", even_list)
print("Odd numbers:", odd_list)

print("Sum of even numbers:", sum(even_list))
print("Sum of odd numbers:", sum(odd_list))

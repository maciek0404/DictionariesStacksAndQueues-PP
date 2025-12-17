def to_binary(number):
    stack = []

    if number == 0:
        return "0"

    while number > 0:
        remainder = number % 2
        stack.append(remainder)
        number //= 2

    binary = ""
    while stack:
        binary += str(stack.pop())

    return binary


n = 18
print("Liczba dziesiętna:", n)
print("Liczba binarna:", to_binary(n))

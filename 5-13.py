def calculate_rpn():
    stack = []

    print("Enter RPN expression element by element.")
    print("Allowed inputs: numbers, + - * / or = to finish")

    while True:
        token = input("> ").strip()

        if token == "=":
            if len(stack) == 1:
                result = stack.pop()
                print("Result:", result)
            else:
                print("Error: invalid RPN expression")
            break

        elif token in ["+", "-", "*", "/"]:
            if len(stack) < 2:
                print("Error: not enough operands")
                continue

            b = stack.pop()
            a = stack.pop()

            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                stack.append(a / b)

        else:
            try:
                stack.append(float(token))
            except ValueError:
                print("Invalid input")
calculate_rpn()
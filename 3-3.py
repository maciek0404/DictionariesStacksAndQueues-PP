def brackets_ok(expression):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in expression:
        # nawias otwierający
        if char in '([{':
            stack.append(char)

        # nawias zamykający
        elif char in ')]}':
            if not stack:
                return False
            top = stack.pop()
            if pairs[char] != top:
                return False

    # jeśli stos pusty – nawiasy poprawne
    return len(stack) == 0


expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}"  # ok
expression2 = "[(2+3]/4)"                  # błąd
expression3 = "(2-3*4+(5/6)"               # błąd


if brackets_ok(expression1):
    print("expression1: nawiasy poprawne")
else:
    print("expression1: nawiasy niepoprawne")

if brackets_ok(expression2):
    print("expression2: nawiasy poprawne")
else:
    print("expression2: nawiasy niepoprawne")

if brackets_ok(expression3):
    print("expression3: nawiasy poprawne")
else:
    print("expression3: nawiasy niepoprawne")

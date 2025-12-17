def reverse_string(text):
    stack = []

    for char in text:
        stack.append(char)

    reversed_text = ""
    while stack:
        reversed_text += stack.pop() #Usunięcie ostatniej pozycji z listy

    return reversed_text

user_input = input("Enter text to reverse: ")
result = reverse_string(user_input)
print("Reversed text:", result)

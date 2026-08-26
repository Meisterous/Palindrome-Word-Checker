class Stack:
    def __init__(self):
        self.list = []

    def push(self, value):
        self.list.append(value)

    def pop(self):
        if self.isEmpty():
            return None
        else:
            return self.list.pop()

    def isEmpty(self):
        return self.list == []


def check_palindrome(text):
    stack = Stack()

    for char in text:
        stack.push(char)

    reversed_text = ""

    while not stack.isEmpty():
        reversed_text += stack.pop()

    if text == reversed_text:
        return True
    else:
        return False

word = input("Input kata: ")

if check_palindrome(word):
    print("Palindrome")
else:
    print("Bukan Palindrome")
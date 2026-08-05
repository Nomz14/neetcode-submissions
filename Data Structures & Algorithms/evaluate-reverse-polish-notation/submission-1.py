from typing import List

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token == "+":
                A = stack.pop()
                B = stack.pop()
                stack.append(B + A)
            elif token == "-":
                A = stack.pop()
                B = stack.pop()
                stack.append(B - A)
            elif token == "*":
                A = stack.pop()
                B = stack.pop()
                stack.append(B * A)
            elif token == "/":
                A = stack.pop()
                B = stack.pop()
                stack.append(int(B / A))
            else:
                stack.append(int(token))

        return stack[0]

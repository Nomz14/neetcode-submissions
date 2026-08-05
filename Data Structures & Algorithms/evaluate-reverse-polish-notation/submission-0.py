class Solution:
    def evalRPN(self, tokens: List[str]) -> int:


        stack = []

        for i in tokens:
            if i not in {"+", "-", "*", "/"}:
                stack.append(int(i))    
            else:
                tmp = stack.pop()
                tmp2 = stack.pop()

                if i == "+":
                    stack.append(tmp2 + tmp)
                if i == "-":
                    stack.append(tmp2 - tmp)
                if i == "*":
                    stack.append(tmp2 * tmp)
                if i =="/":
                    stack.append(int(tmp2 /tmp))
        
        return stack[-1]
    
    

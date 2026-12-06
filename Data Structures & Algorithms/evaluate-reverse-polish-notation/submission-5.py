class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        ops = ["+", "-", "*", "/"]
        for tok in tokens:
            if len(stack) > 1 and tok in ops:
                first = stack.pop()
                second = stack.pop()
                if tok == "+":
                    tmp = first + second
                    stack.append(tmp)
                elif tok == "-":
                    tmp = second - first
                    stack.append(tmp)
                elif tok == "*":
                    tmp = first*second
                    stack.append(tmp)
                else:
                    tmp = int(second / first)
                    stack.append(tmp)
            else:
                stack.append(int(tok))
        return stack[0]
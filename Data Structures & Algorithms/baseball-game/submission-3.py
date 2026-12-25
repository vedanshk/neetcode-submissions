class Solution:
    def calPoints(self, operations: List[str]) -> int:

        stack =  []

        for op in operations:

            if  op not in ["+" , "D" , "C"]:
                stack.append(int(op))
            elif op == "+" and len(stack) >=2: 
                a = stack[-1]
                b = stack[-2]
                stack.append(a+b)
            elif op == "D" and len(stack) >=1:
                a = stack[-1]
                stack.append(a*2)
            elif op == 'C' and len(stack) >=1:
                stack.pop()
            
        

        return sum(stack)
        
class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        matching ={"(": ")" , "{":"}" , "[":"]"}

        for ch in s:
            if ch in matching:
                stack.append(ch)
            else:
                if not stack:
                    return False
                last = stack.pop()
                if matching[last] != ch:
                    return False

        return len(stack) == 0
    
            

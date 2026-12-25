class Solution:
    def isValid(self, s: str) -> bool:
        matching_pair = {"(":")" , "{": "}"  , "[": "]"}
        stack = []
        for ch in s:
            if ch in matching_pair:
                stack.append(ch)
            else:
                if not stack:
                    return False
                last = stack.pop()
                if ch != matching_pair[last]:
                    return False
        

        return len(stack) == 0


        
            

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close = {")": "(", "]": "[", "}": "{"}

        for letter in s:
            if letter in close:
                if stack and stack[-1] == close[letter]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(letter)
        
        if not stack:
            return True
        else:
            return False
            
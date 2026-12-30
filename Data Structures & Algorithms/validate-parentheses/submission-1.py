class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen ={
            ")" : "(",
            "}" : "{",
            "]" : "["
        }

        for i in range(len(s)):
            #if its a closing para
            if (s[i] in closeToOpen):
                if stack and stack[-1] == closeToOpen[s[i]]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(s[i])
        if stack:
            return False
        return True
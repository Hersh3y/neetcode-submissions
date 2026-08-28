class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {')': '(', ']': '[', '}': '{'}
        for i in s:
            if i in hashmap:
                if not stack or stack[-1] != hashmap[i]:
                    return False
                stack.pop()
            else:
                stack.append(i)
        return not stack

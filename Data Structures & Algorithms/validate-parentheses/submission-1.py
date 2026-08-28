class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {')': '(', ']': '[', '}': '{'}
        for i in s:
            if i in hashmap and stack and stack[-1] != hashmap[i]:
                return False
            elif i in hashmap and stack and stack[-1] == hashmap[i]:
                stack.pop()
            else:
                stack.append(i)
        return not stack

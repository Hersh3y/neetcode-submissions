class Solution:
    def numDecodings(self, s: str) -> int:
        hashmap = {len(s):1}
        for i in range(len(s) - 1, -1, -1):
            if s[i] == '0':
                hashmap[i] = 0
            else:
                hashmap[i] = hashmap[i+1]
            if i + 1 < len(s) and (s[i] == '1' or (s[i] == '2' and s[i+1] in "0123456")):
                hashmap[i] += hashmap[i+2]
        return hashmap[0]
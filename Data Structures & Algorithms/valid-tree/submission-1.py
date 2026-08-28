class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        hashmap = {}
        for i in range(n):
            hashmap[i] = []
        for i in edges:
            hashmap[i[0]].append(i[1])
            hashmap[i[1]].append(i[0])
        visited = set()
        
        def dfs(node, prev):
            if node in visited:
                return False
            visited.add(node)
            for i in hashmap[node]:
                if i == prev:
                    continue
                elif not dfs(i, node):
                    return False
            return True
        
        return dfs(0, -1) and len(visited) == n
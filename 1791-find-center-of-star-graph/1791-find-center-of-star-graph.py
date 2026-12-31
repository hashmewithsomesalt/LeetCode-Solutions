class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        result = set.intersection(*map(set, edges))
        answer = result.pop()
        return answer
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq_count = {}
        n = len(arr)

        for i in range(n):
            freq_count[arr[i]] = freq_count.get(arr[i], 0) + 1
        freq_contains_one = []
        for key, value in freq_count.items():
            if value == 1:
                freq_contains_one.append(key)
        
        if len(freq_contains_one) < k:
            return ""
        return freq_contains_one[k - 1]

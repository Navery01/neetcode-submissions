class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        topn = {}
        for num in sorted(nums):
            if num in topn.keys():
                topn[num] += 1  
            else:
                topn[num] = 1
        freq = {}
        for key, value in topn.items():
            if value in freq.keys():
                freq[value].append(key)
            else:
                freq[value] = [key]
        
        res = []
        freq_res = list(freq.keys())
        i = 0
        while i < k:
            max_val = freq_res.pop(freq_res.index(max(freq_res)))
            val = freq[max_val]
            res = res + val

            i += len(val)
        return res
        
        

        
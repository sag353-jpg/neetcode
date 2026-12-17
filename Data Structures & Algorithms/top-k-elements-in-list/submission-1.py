class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        final = []
        while k > 0: 
            final.append(max(freq, key=freq.get))
            freq.pop(max(freq, key=freq.get))
            k -= 1
        return final 



        
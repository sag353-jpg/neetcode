class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        considered = set()
        counter = None
        current = None
        ans = 0

        for num in nums:
            seen.add(num)
        
        for num in nums:

            if num in considered:
                continue

            counter = 1
            considered.add(num)
            current = int(num)

            while current + 1 in seen:

                counter += 1
                current += 1
                considered.add(current)

            current = int(num)

            while current - 1 in seen:

                counter += 1
                current -= 1
                considered.add(current)

            ans = max(ans, counter)

        return ans
            
        
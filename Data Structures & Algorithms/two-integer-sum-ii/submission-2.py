class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        index = {}
        for i in range(len(numbers)):
            if target - numbers[i] in index:
                return [index[target-numbers[i]], i + 1]
            else:
                index[numbers[i]] = i + 1 
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        biggest = 0
        curr = 0
        for num in nums:
            if num == 1:
                curr += 1
            else:
                biggest = max(biggest, curr)
                curr = 0
        return max(biggest, curr)
from collections import deque

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        indicesToReplace = deque()
        nonvals = []

        valIndices = deque()
        nonvalIndices = []
        for i, num in enumerate(nums):
            if num == val:
                valIndices.append(i)
            else:
                nonvalIndices.append(i)
                nonvals.append(i)

        k = len(nums) - len(valIndices)
        nonvalIndicesToReplace = nonvalIndices[k:]
        indicesToReplace = deque(sorted([*valIndices, *nonvalIndicesToReplace]))

        while len(valIndices) > 0 and len(nonvals) > 0:
            valIndices.popleft()
            replaceIndex = indicesToReplace.popleft()
            nonval = nonvals.pop()
            nums[replaceIndex] = nums[nonval]
        return k
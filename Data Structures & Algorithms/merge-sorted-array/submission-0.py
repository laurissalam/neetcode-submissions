class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i1 = 0
        i2 = 0
        results = deque()
        while i1 < m and i2 < n:
            if nums1[i1] >= nums2[i2]:
                results.append(nums2[i2])
                i2 += 1
            else:
                results.append(nums1[i1])
                i1 += 1

        if i2 == n:
            results.extend(nums1[i1:m])
        if i1 == m:
            results.extend(nums2[i2:])
        print(list(results))
        for i, num in enumerate(nums1):
            nums1[i] = results[i]
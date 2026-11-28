class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        i = 0
        j = i + 1

        if n == 1:
            return 1

        while j < n:
            if nums[j] != nums[i]:
                i = i + 1
                nums[i] = nums[j]
            else:
                j = j + 1

        return i+1
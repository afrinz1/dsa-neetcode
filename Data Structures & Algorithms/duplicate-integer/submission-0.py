class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = []
        status = False

        for i in range(len(nums)):
            if nums[i] in seen:
                status = True
                break
            else:
                seen.append(nums[i])

        return status
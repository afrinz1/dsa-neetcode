class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        pref = [1]
        suff = [0]*len(nums)
        suff[-1] = 1
        res = []

        for i in range(1,len(nums)):

            pref.append(pref[i-1]*nums[i-1])

        for i in range(len(nums)-2,-1,-1):

            suff[i] = suff[i+1]*nums[i+1]

        for i in range(len(nums)):

            res.append(pref[i]*suff[i])

        return res


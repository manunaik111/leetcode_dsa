class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total=0
        for i in range(k):
            total+=nums[i]
        maxtotal=total
        start_index=0
        end_index=k
        while end_index<len(nums):
            total-=nums[start_index]
            start_index+=1
            total+=nums[end_index]
            end_index+=1
            maxtotal=max(maxtotal,total)
        return maxtotal/k
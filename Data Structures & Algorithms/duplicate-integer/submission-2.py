class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        iterated_arr = []
        for i in range(len(nums)):
            if(nums[i] in iterated_arr): 
                return True
            iterated_arr.append(nums[i])
            
        return False
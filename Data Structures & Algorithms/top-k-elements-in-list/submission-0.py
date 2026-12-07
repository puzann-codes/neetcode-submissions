class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        my_dict = {}

        for i in nums:
            if i not in my_dict:
                my_dict[i] = 0
            my_dict[i] +=1

        return sorted(my_dict,key=my_dict.get, reverse = True)[:k]

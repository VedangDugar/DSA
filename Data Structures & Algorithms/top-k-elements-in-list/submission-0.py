class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        new_dict = {}

        for i in nums:
            
            new_dict[i] = new_dict.get(i, 0) + 1

        sorted_list = sorted(new_dict, key = new_dict.get)

        return sorted_list[-k:]
#class Solution:
    #def twoSum(self, nums: List[int], target: int):
    #def pick_two_numbers(numbers, index1, index2):
            

    #for index, number in enumerate(nums):
        #needed = number - target
        #needed = nums.index(needed)
        #print (number)
        #if needed in nums:
         #   nums.count(needed) > 1
           

#target = number - needed
# needed is in nums
# number is in nums
# go through nums, find needed
# go through nums, find number
# needed + number = target

from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, num in enumerate(nums):
            needed = target - num

            if needed in seen:
                return [seen[needed], i]

            seen[num] = i
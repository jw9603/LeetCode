'''
1. TwoSum
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order.
'''
# 1. Brute Force - o(n^2)
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

# 2. Hash Table - O(n)
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        target_dict = {}
        for i in range(len(nums)):
            target_num = target - nums[i]
            if target_num in target_dict:
                return [i, target_dict[target_num]]
            target_dict[nums[i]] = i
   
# 3. Two Pointer
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        nums = [[n, i] for i, n in enumerate(nums)]
        nums.sort(key=lambda x: x[0])
        left, right = 0 , len(nums) - 1
        
        while left < right:
            expected_target = nums[left][0] + nums[right][0]
            
            if expected_target == target:
                return [nums[left][1], nums[right][1]]
            elif expected_target < target:
                left += 1
            else:
                right -= 1
        
        
if __name__ == '__main__':
    a = Solution()
    print(a.twoSum(nums= [2, 7, 11, 15], target= 9))
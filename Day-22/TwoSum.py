class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}                                   
        for i, num in enumerate(nums):              
            complement = target - num               
            if complement in seen:                  
                return [seen[complement], i]        
            seen[num] = i   
        return []  # Return an empty list if no solution is found                            

nums = [2, 7, 11, 15]
target = 9

object = Solution()
result = object.twoSum(nums, target)

print(result)  # Output: [0, 1]
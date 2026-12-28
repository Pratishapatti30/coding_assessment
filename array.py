"""Q3. Product of Array Except Self (Medium) Given an integer array nums , return an array answer such that the elements of nums except answer[i] is equal to the product of all nums[i] . You must write an algorithm that runs without using the division operation. Constraints: 2 ≤ nums.length ≤ 105, Example: −30 ≤ nums[i] ≤ 30, result fits in a 32-bit signed integer nums = [1, 2, 3, 4] → Output: [24, 12, 8, 6] Expected Complexity: O(n) time, O(1) extra space (excluding output array)."""
class Solution:
    def productExceptSelf(self, nums):
        out = []
        run = 1
        for v in nums:              # product of everything on the left
            out.append(run)
            run *= v
        run = 1
        for i in range(len(nums) - 1, -1, -1):   # times everything on the right
            out[i] *= run
            run *= nums[i]
        return out

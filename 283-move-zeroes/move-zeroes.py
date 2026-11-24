class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        s = nums.count(0)
        
        for i in range(s):
            nums.remove(0)
            nums.append(0)
                
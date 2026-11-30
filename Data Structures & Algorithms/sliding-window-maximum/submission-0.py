class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_list = []
        l, r = 0, k - 1

        while r < len(nums):
            temp = nums[l]
            for i in range(l, r + 1):
                temp = max(nums[i], temp)
            max_list.append(temp)
            l += 1
            r += 1
        
        return max_list
        
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #bs for crossover
        #bs for target

        l, r = 0, len(nums) - 1
        while l < r:
            mid = l + (r-l) // 2
            if nums[mid] > nums[-1]:
                l = mid + 1

            else: 
                r = mid

        crossover = l
        if target > nums[-1]:
            l, r = 0, crossover - 1

        else:
            l,r = crossover, len(nums) - 1


        while l <= r:
            mid = l + (r-l) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                l = mid + 1
            if nums[mid] > target:
                r = mid - 1
        return -1

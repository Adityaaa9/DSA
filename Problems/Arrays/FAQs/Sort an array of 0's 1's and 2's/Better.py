from typing import List
class Solution:
    # Function to sort the array containing only 0s, 1s, and 2s
    def sortZeroOneTwo(self, nums):
        cnt0 = 0
        cnt1 = 0
        cnt2 = 0

        # Counting the number of 0s, 1s, and 2s in the array
        for num in nums:
            if num == 0:
                cnt0 += 1
            elif num == 1:
                cnt1 += 1
            else:
                cnt2 += 1

        """ Placing the elements in the
            original array based on counts """
        # placing 0's
        for i in range(cnt0):
            nums[i] = 0

        # placing 1's
        for i in range(cnt0, cnt0 + cnt1):
            nums[i] = 1

        # placing 2's
        for i in range(cnt0 + cnt1, len(nums)):
            nums[i] = 2

if __name__ == "__main__":
    nums = [0, 2, 1, 2, 0, 1]
    
    # Create an instance of Solution class
    sol = Solution()
    
    sol.sortZeroOneTwo(nums)
    
    # Print the array elements after sorting
    print("After sorting:")
    print(" ".join(map(str, nums)))


# https://app.notion.com/p/Better-42cf79cdb3f9804096cac46f85d2ff8e
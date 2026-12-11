class Solution:
    # Function to get the next permutation of given array
    def nextPermutation(self, nums):
        n = len(nums)  # Size of the given array

        # To store the index of the first smaller element from right
        ind = -1

        # Find the first index from the end where nums[i] < nums[i+1]
        for i in range(n-2, -1, -1):
            if nums[i] < nums[i+1]:
                ind = i
                break

        ''' If no such index exists, array is in descending order
            So, reverse it to get the smallest permutation '''
        if ind == -1:
            nums.reverse()
            return

        # Find the element just greater than nums[ind] from the end
        for i in range(n-1, ind, -1):
            if nums[i] > nums[ind]:
                nums[i], nums[ind] = nums[ind], nums[i]  # Swap with nums[ind]
                break

        # Reverse the right half to get the next smallest permutation
        nums[ind+1:] = reversed(nums[ind+1:])
        return

if __name__ == "__main__":
    nums = [1, 2, 3]

    ''' Creating an instance of 
        Solution class '''
    sol = Solution()

    # Output the original array
    print("Given array: ", end="")
    for x in nums:
        print(x, end=" ")

    # Function call to get the next permutation of given array
    sol.nextPermutation(nums)

    # Output the next permutation
    print("\nNext Permutation: ", end="")
    for x in nums:
        print(x, end=" ")


# https://app.notion.com/p/Optimal-433f79cdb3f9802cbef8e009dad9af95
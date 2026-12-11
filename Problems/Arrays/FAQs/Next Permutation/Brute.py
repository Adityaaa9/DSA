from typing import List

class Solution:
    # Function to get the next permutation of given array
    def nextPermutation(self, nums: List[int]) -> None:
        # Get all the Permutations
        ans = self.getAllPermutations(nums)

        index = -1  # Current permutation index

        ''' Perform a linear search to get the
        permutation of current permutation '''
        for i in range(len(ans)):
            if list(nums) == ans[i]:
                index = i
                break

        # Store the next permutation in-place
        next_perm = ans[0] if index == len(ans) - 1 else ans[index + 1]
        for i in range(len(nums)):
            nums[i] = next_perm[i]

        return

    ''' Function to generate all permutations of 
    the given array in sorted order '''
    def getAllPermutations(self, nums: List[int]) -> List[List[int]]:
        ans = []  # To store the permutation

        # Recursive Helper function call 
        self.helperFunc(0, nums, ans)

        ans.sort()  # Sort the permutations
        return ans  # Return the result

    # Helper function to get all the permutations of the given array
    def helperFunc(self, ind: int, nums: List[int], ans: List[List[int]]) -> None:

        # Base case
        if ind == len(nums):
            # Add the permutation to the answer
            ans.append(nums[:])
            return

        # Traverse the array
        for i in range(ind, len(nums)):
            nums[ind], nums[i] = nums[i], nums[ind]  # Swap-In

            # Recursively call the helper function
            self.helperFunc(ind + 1, nums, ans)

            nums[ind], nums[i] = nums[i], nums[ind]  # Swap-Out

        return

if __name__ == "__main__":
    nums = [1, 2, 3]

    ''' Creating an instance of 
    Solution class '''
    sol = Solution()

    # Output
    print("Given array: ", end="")
    for x in nums:
        print(x, end=" ")

    # Function call to get the next permutation of given array
    sol.nextPermutation(nums)

    # Output
    print("\nNext Permutation: ", end="")
    for x in nums:
        print(x, end=" ")


# https://app.notion.com/p/Brute-433f79cdb3f980708f6ec4217535eb38
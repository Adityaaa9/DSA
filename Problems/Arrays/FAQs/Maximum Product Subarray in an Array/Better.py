class Solution:
    # Function to find maximum product subarray
    def maxProduct(self, nums):
        # Initialize result with first element of nums
        result = nums[0]

        """ Iterate through each element
        as a starting point of subarray """
        for i in range(len(nums)):
            # Initialize p with nums[i]
            p = nums[i]

            """ Iterate through subsequent elements
            to form subarrays starting from nums[i] """
            for j in range(i + 1, len(nums)):
                
                """ Update result with the
                max of current result and p """
                result = max(result, p)

                # Update p by multiplying with nums[j]
                p *= nums[j]

            # Update result for subarray ending at nums[i]
            result = max(result, p)

        # Return maximum product subarray found
        return result

if __name__ == "__main__":
        nums = [4, 5, 3, 7, 1, 2]

        # Create an instance of the Solution class
        sol = Solution()

        maxProd = sol.maxProduct(nums)

        # Print the result
        print("The maximum product subarray:", maxProd)
# https://app.notion.com/p/Better-448f79cdb3f980aabb67cf6fc0c15ba1
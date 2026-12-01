from typing import List

class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        n = len(nums)
        
        # Set to store unique quadruplets
        st = set()
        
        # Checking all possible quadruplets
        for i in range(n):
            for j in range(i + 1, n):
                # Set to store elements seen so far in the loop
                hashset = set()
                
                for k in range(j + 1, n):
                    # Calculate the fourth element needed to reach target
                    summ = nums[i] + nums[j] + nums[k]
                    fourth = target - summ
                    
                    """ Find if fourth element exists in
                    hashset (complements seen so far)"""
                    if fourth in hashset:
                        
                        # Found a quadruplet that sums up to target
                        temp = sorted([nums[i], nums[j], nums[k], fourth])
                        st.add(tuple(temp))
                    
                    # Insert the kth element into hashset for future checks
                    hashset.add(nums[k])
        
        # Convert set to list (unique quadruplets)
        ans = [list(t) for t in st]
        return ans

if __name__ == "__main__":
    nums = [4, 3, 3, 4, 4, 2, 1, 2, 1, 1]
    target = 9
    
    # Create an instance of Solution class
    sol = Solution()
    
    ans = sol.fourSum(nums, target)
    
    # Print the result
    print("The quadruplets are:")
    for quad in ans:
        print(quad)
# https://app.notion.com/p/Better-429f79cdb3f980dca056e22af60ecc56
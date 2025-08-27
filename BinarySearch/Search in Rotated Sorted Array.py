# 33. Search in Rotated Sorted Array
# Medium
# Topics
# premium lock icon
# Companies
# There is an integer array nums sorted in ascending order (with distinct values).

# Prior to being passed to your function, nums is possibly left rotated at an unknown index k (1 <= k < nums.length) such that the resulting array is [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]] (0-indexed). For example, [0,1,2,4,5,6,7] might be left rotated by 3 indices and become [4,5,6,7,0,1,2].

# Given the array nums after the possible rotation and an integer target, return the index of target if it is in nums, or -1 if it is not in nums.

# You must write an algorithm with O(log n) runtime complexity.

 

# Example 1:

# Input: nums = [4,5,6,7,0,1,2], target = 0
# Output: 4
# Example 2:

# Input: nums = [4,5,6,7,0,1,2], target = 3
# Output: -1
# Example 3:

# Input: nums = [1], target = 0
# Output: -1


class Solution:
    def search(self, nums, k):
        n  = len (nums)
        low , high = 0 , len ( nums)-1
        while (low <= high):
            mid = (low + high )//2
            if nums[mid] == k:
                return mid
            elif nums[low ] <= nums[mid]:
                if nums[low] <= k <= nums[mid]:
                    high = mid -1
                else :
                    low = mid +1
            else :
                if nums[mid] <= k <= nums[high]:
                    low =mid+1
                else :
                    high = high -1
        return -1
















# 81. Search in Rotated Sorted Array II
# Medium
# Topics
# premium lock icon
# Companies
# There is an integer array nums sorted in non-decreasing order (not necessarily with distinct values).

# Before being passed to your function, nums is rotated at an unknown pivot index k (0 <= k < nums.length) such that the resulting array is [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]] (0-indexed). For example, [0,1,2,4,4,4,5,6,6,7] might be rotated at pivot index 5 and become [4,5,6,6,7,0,1,2,4,4].

# Given the array nums after the rotation and an integer target, return true if target is in nums, or false if it is not in nums.

# You must decrease the overall operation steps as much as possible.

 

# Example 1:

# Input: nums = [2,5,6,0,0,1,2], target = 0
# Output: true
# Example 2:

# Input: nums = [2,5,6,0,0,1,2], target = 3
# Output: false
 

# Constraints:

# 1 <= nums.length <= 5000
# -104 <= nums[i] <= 104
# nums is guaranteed to be rotated at some pivot.
# -104 <= target <= 104
 

# Follow up: This problem is similar to Search in Rotated Sorted Array, but nums may contain duplicates. Would this affect the runtime complexity? How and why?










class Solution:
    def search(self, arr: List[int], x: int) -> bool:
        n = len(arr)
        low, high = 0, n - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] == x:
                return True

            # Optional but important for duplicates like [1,1,1,0,1]
            if arr[low] == arr[mid] == arr[high]:
                low += 1
                high -= 1
                continue

            if arr[mid] <= arr[high]:
                # right half is sorted
                # ❌ was: if arr[mid] < x < arr[high]:
                if arr[mid] < x <= arr[high]:   # ✅ include equality on the right bound
                    low = mid + 1
                else:
                    high = mid - 1
            else:
                # left half is sorted
                # ❌ was:
                # if arr[low] < x < arr[mid]:
                #     low = mid + 1     # ❌ wrong direction
                # else:
                #     high = mid - 1
                if arr[low] <= x < arr[mid]:    # ✅ include equality on the left bound
                    high = mid - 1              # ✅ move toward left half
                else:
                    low = mid + 1               # ✅ otherwise go right

        return False

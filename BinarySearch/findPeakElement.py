# Find peak element


# 0

# 100
# Medium

# Given an array arr of integers. A peak element is defined as an element greater than both of its neighbors.

# Formally, if arr[i] is the peak element, arr[i - 1] < arr[i] and arr[i + 1] < arr[i].



# Find the index(0-based) of a peak element in the array. If there are multiple peak numbers, return the index of any peak number.



# Note:

# As there can be many peak values, 1 is given as output if the returned index is a peak number, otherwise 0.

# Examples:
# Input : arr = [1, 2, 3, 4, 5, 6, 7, 8, 5, 1]

# Output: 7

# Explanation: In this example, there is only 1 peak that is at index 7.

# Input : arr = [1, 2, 1, 3, 5, 6, 4]

# Output: 1

# Explanation: In this example, there are 2 peak numbers at indices 1 and 5. We can consider any of them.





# If n == 1: This means the array size is 1. If the array contains only one element, we will return that index i.e. 0.
# If arr[0] > arr[1]: This means the very first element of the array is the peak element. So, we will return the index 0.
# If arr[n-1] > arr[n-2]: This means the last element of the array is the peak element. So, we will return the index n-1.
# Place the 2 pointers i.e. low and high: Initially, we will place the pointers excluding index 0 and n-1 like this: low will point to index 1, and high will point to index n-2 i.e. the second last index.
# Calculate the ‘mid’: Now, inside a loop, we will calculate the value of ‘mid’ using the following formula:
# mid = (low+high) // 2 ( ‘//’ refers to integer division)
# Check if arr[mid] is the peak element:
# If arr[mid] > arr[mid-1] and arr[mid] > arr[mid+1]: If this condition is true for arr[mid], we can conclude arr[mid] is the peak element. We will return the index ‘mid’.
# If arr[mid] > arr[mid-1]: This means we are in the left half and we should eliminate it as our peak element appears on the right. So, we will do this:
# low = mid+1.
# Otherwise, we are in the right half and we should eliminate it as our peak element appears on the left. So, we will do this: high = mid-1. This case also handles the case for the index ‘mid’ being a common point of a decreasing and increasing sequence. It will consider the left peak and eliminate the right peak.







class Solution:
    def findPeakElement(self, arr):
        n = len(arr)
        if n == 0:
            return -1  # no peak exists

        if n == 1:
            return 0  # single element is peak

        # check boundaries
        if arr[0] > arr[1]:
            return 0
        if arr[n-1] > arr[n-2]:
            return n-1

        low, high = 1, n-2  # search inside (ignore already checked edges)

        while low <= high:
            mid = (low + high) // 2

            if arr[mid-1] < arr[mid] and arr[mid] > arr[mid+1]:
                return mid
            elif arr[mid] < arr[mid+1]:
                low = mid + 1
            else:
                high = mid - 1

        return -1  # should not reach if input has at least one peak

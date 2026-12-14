class Solution:

    def reverseInGroups(self, arr, k):
        n = len(arr)
        for i in range(0, n, k):
            left = i

            # Determine the right point for the current sub-array.
            right = min(i + k, n) - 1

            # Reverse the sub-array from arr[left] to arr[right].
            while left < right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1

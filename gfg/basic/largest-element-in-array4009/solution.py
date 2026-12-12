class Solution:
    def largest(self, arr):
        # code here
        max_arr=arr[0]
        for i in arr:
            if i>max_arr:
                max_arr=i
        return max_arr

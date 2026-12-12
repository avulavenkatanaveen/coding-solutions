class Solution:
    def getMinMax(self, arr):
        # code here
        max_arr=arr[0]
        min_arr=arr[0]
        for i in arr:
            if i>max_arr:
                max_arr=i
            if i<min_arr:
                min_arr=i
        return [min_arr,max_arr]
                
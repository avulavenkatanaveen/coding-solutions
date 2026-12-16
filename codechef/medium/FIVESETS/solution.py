# cook your dish here
n,s=map(int,input().split())
if s<=4*n:
    print(0)
else:
    print(s-4*n)

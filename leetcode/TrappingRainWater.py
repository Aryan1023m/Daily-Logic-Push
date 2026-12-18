t=int(input())
for _ in range(t):
    height=list(map(int, input().split()))

    # height = [0,1,0,2,1,0,1,3,2,1,2,1]
    n=len(height)
    left_max=[0]*n
    right_max=[0]*n

    left_max[0]=height[0]
    for i in range(1,n):
        left_max[i]=max(left_max[i-1],height[i])
    right_max[n-1]=height[n-1]
    for j in range(n-2,-1,-1):
        right_max[j]=max(right_max[j+1],height[j])

    ttl_wtr=0
    for i in range(n):
        ttl_wtr+=min(left_max[i],right_max[i])-height[i]
    print(ttl_wtr)

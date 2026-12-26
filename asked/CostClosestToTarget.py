def checkCost(breadCost, fillingCost, target):
    best=min(breadCost)
    def dfs(i,cost):
        nonlocal best
        if i==len(fillingCost):
            if abs(cost-target)<abs(best-target):
                best=cost
            elif abs(cost-target)==abs(best-target):
                best=min(cost,best)
            return
        
        dfs(i+1,cost)
        dfs(i+1,cost+fillingCost[i])
        dfs(i+1,cost+2*fillingCost[i])

    for b in breadCost:
        dfs(0,b)
    return best

t=int(input())
for _ in range(t):
    breadCost=list(map(int, input().split()))
    fillingCost=list(map(int, input().split()))
    target=int(input())
    print(checkCost(breadCost,fillingCost,target))

    # [5,7]
    # [2,3]
    # 10
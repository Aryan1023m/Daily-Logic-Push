def gradeBand(n,nums):
    Agrade=Bgrade=Cgrade=Dgrade=Egrade=Fgrade=0
    for i in range(n):
        if nums[i]>=90 and nums[i]<=100:
            Agrade+=1
        elif nums[i]>=80 and nums[i]<=89:
            Bgrade+=1
        elif nums[i]>=70 and nums[i]<=79:
            Cgrade+=1
        elif nums[i]>=60 and nums[i]<=69:
            Dgrade+=1
        elif nums[i]>=50 and nums[i]<=59:
            Egrade+=1
        elif nums[i]>=0 and nums[i]<=49:
            Fgrade+=1
        else:
            return "Invalid Marks."
    maxCount=max(Agrade,Bgrade,Cgrade,Dgrade,Egrade,Fgrade)
    if Agrade==maxCount:
        return "A"
    elif Bgrade==maxCount:
        return "B"
    elif Cgrade==maxCount:
        return "C"
    elif Dgrade==maxCount:
        return "D"
    elif Egrade==maxCount:
        return "E"
    else:
        return "F"

t=int(input())
for _ in range(t):
    n=int(input())
    nums=list(map(int, input().split()))
    print(gradeBand(n,nums))

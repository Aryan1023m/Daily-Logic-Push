def vendorsOps(n,vendors,m,operations):
    registeredVendors=set(vendors)
    activeVendor=set()
    blockedAttempt=0
    checkRequest=0

    for op in operations:
        operation=op[0]
        vendor_id=int(op[1])

        if operation=="ENTRY":
            if vendor_id in registeredVendors:
                activeVendor.add(vendor_id)
            else:
                blockedAttempt+=1

        elif operation=="CHECK":
            checkRequest+=1

        elif operation=="EXIT":
            if vendor_id in activeVendor:
                activeVendor.discard(vendor_id)

    return len(activeVendor), blockedAttempt, checkRequest
t=int(input())
for _ in range(t):
    n=int(input())
    vendors=list(map(int, input().split()))
    m=int(input())
    operations=[]
    for _ in range(m):
        ops=input().split()
        operations.append(ops)
    print(*vendorsOps(n,vendors,m,operations))
        
def calcDiscount(amount):
    if amount<1000:
        discount=amount-amount*0.05
    elif amount>=1000 and amount<5000:
        discount=amount-amount*0.10
    elif amount>=5000:
        discount=amount-amount*0.15

    return discount

t=int(input())
for _ in range(t):
    amount=int(input())
    ans=calcDiscount(amount)
    print(f"{ans:.2f}")


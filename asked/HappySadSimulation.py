def calcSimulation(happy):
    sad=0.0
    for i in range(4):
        new_happy=0.30*happy+0.50*sad
        new_sad=0.70*happy+0.50*sad       

        happy=new_happy
        sad=new_sad
    return f"{happy:.2f}",f"{sad:.2f}"

t=int(input())
for _ in range(t):
    happy=int(input())
    print(*calcSimulation(happy))

# Question 2 Problem: Happy–Sad State Simulation
# You are given an integer N, representing the number of
# people initially in the Happy state.
# At each iteration, people transition between states
# according to the following rules:
# • From Happy state:
# • 70% become Sad
# • 30% remain Happy
# • From Sad state:
# • 50% remain Sad
# • 50% become Happy
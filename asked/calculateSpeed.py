def calcSpeed(distance, time):
    if time<1 or time>60:
        return "Error"
    #time_in_hr=time/60
    return int(distance*60//time)
    
t=int(input())
for _ in range(t):
    distance=int(input())
    time=int(input())
    print(calcSpeed(distance,time))
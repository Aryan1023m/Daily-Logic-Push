def parkingFineCalc(hours):
    if hours<=2:
        return 100
    elif hours>2 and hours<=5:
        return 50
    elif hours>5:
        return 20
    
hours=int(input())
print(parkingFineCalc(hours))
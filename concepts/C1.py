a = 10  # 'a' value 10 store nahi karta, sirf memory mein bane int object 10 ka reference hai
b = a   # Ab 'a' aur 'b' dono same object (10) ko point kar rahe hain

a += 5  # int immutable hai, isliye 10 modify nahi hua; 'a' ab naye object (15) ko point kar raha hai

print(a)       # 15 (naya object)
print(b)       # 10 (purana object)
print(a == b)  # False (dono ki values alag hain)
print(a is b)  # False (dono ab alag-alag objects ko point kar rahe hain)



import math
def circle(radius):
    area=math.pi * radius * radius
    cir = 2 * math.pi * radius
    return round(area,4) , round(cir,4)

r=int(input("Enter radius: "))
a,c = circle(r)
print("Area: ",a)
print("Circumference: ",c)
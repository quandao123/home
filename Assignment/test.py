import math
def unit_price(diameter, price):
    area_m2 = (math.pi * (diameter / 2)**2) / 10000
    return price / area_m2
d1 = float(input("Pizza 1 diameter (cm): "))
p1 = float(input("Pizza 1 price ($): "))
d2 = float(input("Pizza 2 diameter (cm): "))
p2 = float(input("Pizza 2 price ($): "))
u1, u2 = unit_price(d1, p1), unit_price(d2, p2)
print(f"Unit Price: P1={u1:.2f}usd/m2 vs P2={u2:.2f}usd/m2")
if u1 < u2:
    print("Pizza 1 is better value.")
elif u2 < u1:
    print("Pizza 2 is better value.")
else:
    print("Same value.")

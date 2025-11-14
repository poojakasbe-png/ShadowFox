# 2. In a village, there is a circular pond with a radius of 84 meters. Calculate the area of the pond using the formula: Circle Area = πr^2. 
radius=84
pi=3.14
water_per_sq_meter=1.4
Area_of_pond=pi*(radius**2)
total_water=int(Area_of_pond*water_per_sq_meter)

print("Pond area :",Area_of_pond,"sq meters")
print("Total Water : ",total_water,"litres")
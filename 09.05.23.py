#Peyton Baker
import math 
def main():
    
    diam = float(input("Please type in a number for the diameter of the silo in meters "))
    
    height = float(input("Please type in a number for the height of the silo in meters "))
    radius = diam/2
    r = radius

    volume_cylinder = float((math.pi *(r**2))*height)
    
    volume_hemisphere= float((2/3)*math.pi*(r**3))
    
    total_volume= volume_hemisphere + volume_cylinder
    
    #surface_area_of_sphere = (4*math.pi*((r)**2))
    
    footprint_area = float((math.pi*(r**2)))
    
    paint_coverage = float((2*math.pi*r*height)+(2*math.pi*(r**2)))

    
    print (f"With a diameter of {diam} meters, and a height of {height} meters,", end="")
    print (f" the silo will cover a footprint area of {footprint_area} square meters,", end="")
    print (f" a volume of {total_volume} cubic meters and require ", end="")
    print (f"{paint_coverage} square meters of paint")
    #print(f"The surface area of a sphere = {surface_area_of_sphere} ")
    
main()
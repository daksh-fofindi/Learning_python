"""
Define a circle class to creaate a circle with radius r using the constructor
Define an area method of the class which calculates the area of the circle
define a perimeter method of the class which allows you to calculate the perimeter of the circle
"""

import math

class Circle:
    def __init__(self, r):
        self.r = r
      

    def area(self):
        area = (math.pi)*((self.r)**2)
        return area
    
    def perimeter(self):
        perimeter = 2*(math.pi)*(self.r)
        return perimeter
    
r1 = float(input("SEnter the value of radius of a circle: "))

c1 = Circle(r1)
c1.area()
c1.perimeter()
print("The value of circle area is: ", c1.area())
print("The value of circle perimeter is: ", c1.perimeter())
        

    
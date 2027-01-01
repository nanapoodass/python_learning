from Robot import Robot
from Person import Person

r1 = Robot("Jerry", 100, "red")
p1 = Person("Alice", 30, r1)

r1.introduceSelf()

p1.greet()
p1.showRobot()
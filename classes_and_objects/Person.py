class Person:
    def __init__(self, name, age, robot):
        self.name = name
        self.age = age
        self.robot = robot


    def greet(self):
        print(f"Hello, I am {self.name}")

    def showRobot(self):
        print(f"My robot is {self.robot.name}")
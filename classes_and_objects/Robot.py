class Robot:
    def __init__(self, name, weight, color):
        self.name = name
        self.weight = weight
        self.color = color


    def introduceSelf(self):
        print(f"Hello, I am {self.name}")
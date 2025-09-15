class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        s = f'({self.x}, {self.y})'
        return s
    
def origin():
    x = Point(0, 0)
    return x
    
x = origin()
print(x)
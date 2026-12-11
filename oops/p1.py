class Student:
    @staticmethod
    def hello():
        print("Namma Clg")
        
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi", self.name, "your avg score is:", sum/3)


s1 = Student("Shiva", [95,97,99])
s1.get_avg()
s1.hello()
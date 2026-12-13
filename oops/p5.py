class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math

    @property
    def calcPercentage(self):
        return str((self.phy + self.chem + self.math)/3) + "%"

stu1 = Student(98, 97, 89)
print(stu1.percentage)

stu1.phy = 92
print(stu1.phy)
stu1.calcPercentage()
print(stu1.percentage)
 
        
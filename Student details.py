class student :
    stream = 'cse'

    def __init__(self, roll) :
        self.roll = roll

    def setAddress(self, Address) :
        self.Address = Address
    def getAddress(self) :
        return self.Address

add = student(101)
add.setAddress("2206 Hiltons Views Mabelreighn Harare")
print(add.getAddress())

a = student(101)
b = student(102)

print(a.stream)
print(b.stream)
print(a.roll)

print(student.stream)

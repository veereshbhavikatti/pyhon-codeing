class student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks

    def disply_details(self):
        print("name:",self.name)
        print("age:",self.age)
        print("marks:",self.marks)

s1=student("veeresh",22,85)

s1.disply_details()
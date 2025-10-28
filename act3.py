class Person:
    def __init__(self, fn, ln):
        self.fn = fn
        self.ln = ln
    def printn(self):
        print(self.fn,self.ln)
class Student(Person):
    def __init__(self, fn, ln, year):
        super().__init__(fn, ln)
        self.gry = year
    def dspyr(self):
        print(f"Graduated in {self.gry}")

x= Student("Klein", "Moretti", 2021)
x.printn()
x.dspyr()
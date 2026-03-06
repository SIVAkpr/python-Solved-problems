#write a program with class student used to store name, regno, dept,marks in 6 subjects
#as list and display marks

class student():
    def __init__(self,name,regno,dept):
        self.name=name
        self.regno=regno
        self.dept=dept
        self.marks=[]
    def mark(self):
        for i in range(6):
            m=int(input(f"Enter mark of subject, {i+1} :"))
            self.marks.append(m)
    def display(self):
        print(self.name,"got",self.marks)
p=student("siva",19388,"ece")
p.mark()
p.display()

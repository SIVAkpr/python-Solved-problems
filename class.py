class Employee:
    empCount=0
    def __init__(self,name,design,salary):
        self.name=name
        self.design=design
        self.salary=salary
        Employee.empCount+=1
    def displayCount(self):
        print("there are %d employees" %Employee.empCount)
    def displayDetails(self):
        print("Name: ",self.name, ", Designation:",self.design,",Salary:",self.salary)
e1=Employee("Farhan","Manager",100000)
e2=Employee("Mike","Team Leader",90000)
e3=Employee("Niyam","Programmer",80000)
e4=Employee("Ojas","Office Assistant",60000)
e4.displayCount()
print("Details of second employee - \n")
e2.displayDetails()

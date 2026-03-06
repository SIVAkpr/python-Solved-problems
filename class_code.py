#QUESTION 
#write a progra, that has a class person storing names and date of birth of a person.
#the program should subtract the dob from today's date to find out whether person is
#eligible to vote or not

import datetime
class person():
   def __init__(self,name,dob):
       self.name=name
       self.dob=dob
   def check(self):
       today=datetime.date.today()
       print(datetime.date(today.year,self.dob.month,self.dob.day))
       age=today.year-self.dob.year
       if today<datetime.date(today.year,self.dob.month,self.dob.day):
           age=age-1
       if age>=18:
           print(self.name," eligible to vote")
       else:
           print("not eligible")
p=person("Saesha",datetime.date(1998,12,11))
p.check()


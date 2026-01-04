class Parrot:
    species ="Bird"
    def __init__(self,name,age):
        self.name = name
        self.age = age
ob1 = Parrot("Pragati",3)
ob2 = Parrot("Gatik",4)
print("Pragati is a species of {}".format(ob1.species))
print("Gatik is a species of {}".format(ob2.species))
print("{} is {} years old ".format(ob1.name,ob1.age))  
print("{} is {} years old ".format(ob2.name,ob2.age))
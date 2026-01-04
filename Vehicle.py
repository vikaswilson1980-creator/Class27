class Vehicle:
    def __init__(self,maxspeed,mileage):
        self.maxspeed = maxspeed
        self.mileage = mileage
modelx = Vehicle(240,18)
modely = Vehicle(210,15)
modelz = Vehicle(180,13)
print("Modelx mileage",modelx.mileage)
print("Modelx speed",modelx.maxspeed)
print("Modely mileage",modely.mileage)
print("Modely speed",modely.maxspeed)
print("Modelz mileage",modelz.mileage)
print("Modelz speed",modelz.maxspeed)

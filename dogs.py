class Dog:
    animal = "Dog"
    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour
dog1 = Dog("Labrador", "Golden")
dog2 = Dog("German Shepherd", "Black & Brown")
dog1.display_details()
dog2.display_details()

class dog:
    def __init__(self , name):
        self.name = name
    
    def eating(self):
        print("Eating...")

    def sleeping(self):
        print("Sleeping...")

class animal(dog):
    def bark(self):
            print("Woof!")

my_dog = animal("Scooby")
my_dog2 = dog("pluto")

print(my_dog.eating())
print(my_dog2.sleeping())



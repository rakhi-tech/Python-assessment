class Animal:
    def sound(self):
        print("animal makes sound")

class Dog(Animal):
    def sound(self):
        print("dog barks")
d=Dog()
d.sound()
    
        
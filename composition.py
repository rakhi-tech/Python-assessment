class Engine:
    def __init__(self,engine_power,horse_power):
        self.engine_power=engine_power
        self.horse_power=horse_power
class car:
    def __init__(self,brand,engine):
        self.engine=engine
        self.brand=brand
        self.engine=engine
    def display(self):
        print("brand of car:",self.brand)
        print("type of engine:",self.engine)
        print("display horsepower",self.engine.horse_power)
E=Engine("petrol",120)
c=car("honda",E)
c.display()

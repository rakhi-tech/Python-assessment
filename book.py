import threading
import time
import random
class Book:
    def __init__(self,b_id,b_name,a_name,price):
        self.b_id=b_id
        self.b_name=b_name
        self.a_name=a_name
        self.__price=0
        self.set_price(price)
    def get_price(self):
        return self.__price
    def set_price(self,price):
     try:
        if price <= 0:
            raise ValueError("invalid price:")
        self.__price=price
     except ValueError as e:
         print("error",e)


    
        
    def calculate_price(self,quantity):
        return self.__price*quantity
    def __str__(self):
        return f" {self.b_id},{self.b_name},{self.a_name},{self.get_price()}"
    
    def display(self):
        print("book id is",self.b_id)
        print(" book name is",self.b_name)
        print("book author name is",self.a_name)
class library:
    def __init__(self):
        self.book=[]
    def __add__(self,book):
        self.book.append(book)
    def displayall(self):
        for b in self.book:
            b.display()

def report():
    print("library repoert is generating")
    time.sleep(2)
    print("report is genereated succesfully")
r=threading.Thread(target=report())
        

b_id=random.randint(100,1000)
b_name=input("Enter the name:")
a_name=input("enter the author:")
price=int(input("Enter the price:"))

b=Book(b_id,b_name,a_name,price)
print("total:",b.calculate_price(4))
b.display()
l=library()
l+b
l.displayall()
print(b)
r.start()
r.join()
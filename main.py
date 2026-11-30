from book import Book
import random
class Novel(Book):
    pass
b_id=random.randint(100,1000) 
n=Novel(b_id,"rakhi","rahul",1000)
n.display()
#a) Write a mongo DB program to create a "Books" collection having
# fields : Title, Author, Publisher, Price. Write a code to proform
# following operations :
#      i) Insert 5 documents into Books collection.
#      ii) Retrieve books whose publisher is 'pearson'.
#      iii) Retrieve books whose price is between 400 to 600.
#      iv) Retrieve books in the descending order of price.
#       v) Update the price of book by 10% whose title is 'Python'.
#      vi) Update the title of a book whose author is 'Guido' and publisher
#           is 'BPB'.
#      vii) Delete books whose price is greater than 500.


# Import MongoClient
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = client["LibraryDB"]
books = db["Books"]

# i) Insert 5 documents
books.insert_many([
    {"Title": "Python", "Author": "Guido", "Publisher": "BPB", "Price": 500},
    {"Title": "Java", "Author": "James", "Publisher": "Pearson", "Price": 450},
    {"Title": "C++", "Author": "Bjarne", "Publisher": "Pearson", "Price": 550},
    {"Title": "JavaScript", "Author": "Brendan", "Publisher": "OReilly", "Price": 400},
    {"Title": "Data Science", "Author": "Joel", "Publisher": "BPB", "Price": 600}
])

# ii) Retrieve books whose publisher is 'pearson'
print("Books by Pearson:")
for b in books.find({"Publisher": "Pearson"}):
    print(b)

# iii) Retrieve books with price between 400 to 600
print("\nBooks priced between 400 and 600:")
for b in books.find({"Price": {"$gte": 400, "$lte": 600}}):
    print(b)

# iv) Retrieve books in descending order of price
print("\nBooks in descending order of price:")
for b in books.find().sort("Price", -1):
    print(b)

# v) Update the price of book by 10% whose title is 'Python'
books.update_one(
    {"Title": "Python"},
    {"$mul": {"Price": 1.1}}  # multiply price by 1.1
)

# vi) Update the title of a book whose author is 'Guido' and publisher is 'BPB'
books.update_one(
    {"Author": "Guido", "Publisher": "BPB"},
    {"$set": {"Title": "Python Advanced"}}
)

# vii) Delete books whose price is greater than 500
books.delete_many({"Price": {"$gt": 500}})

# Display remaining books
print("\nRemaining Books:")
for b in books.find():
    print(b)

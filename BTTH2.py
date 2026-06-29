from fastapi import FastAPI

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2020,
        "is_available": True,
    },
    {
        "id": 2,
        "title": "Web Development",
        "author": "Tran Thi B",
        "category": "web",
        "year": 2021,
        "is_available": False,
    },
    {
        "id": 3,
        "title": "Database Design",
        "author": "Le Van C",
        "category": "database",
        "year": 2019,
        "is_available": True,
    },
    {
        "id": 4,
        "title": "Network Basics",
        "author": "Pham Thi D",
        "category": "network",
        "year": 2018,
        "is_available": True,
    },
    {
        "id": 5,
        "title": "Advanced Python",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2024,
        "is_available": False,
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Nguyen Van A",
        "category": "web",
        "year": 2023,
        "is_available": True,
    },
]

app = FastAPI()


@app.get("/books/available")
def get_book_true():
    is_available = True
    available_book = []
    for book in books:
        if book["is_available"] == True:
            available_book.append(book)
    return available_book


@app.get("/books/borrowed")
def get_book_borrowed():
    is_available = True
    available_book = []
    for book in books:
        if book["is_available"] == False:
            available_book.append(book)
    return available_book

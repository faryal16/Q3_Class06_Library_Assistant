from typing import TypedDict, List

class Book(TypedDict):
    title: str
    author: str
    genre: str
    copies: int

BOOK_DB: List[Book] = [
    {
        "title": "Harry Potter",
        "author": "J.K. Rowling",
        "genre": "Fantasy",
        "copies": 5
    },
    {
        "title": "Lord of the Rings",
        "author": "J.R.R. Tolkien",
        "genre": "Fantasy",
        "copies": 2
    },
    {
        "title": "Python Programming",
        "author": "John Zelle",
        "genre": "Education",
        "copies": 0
    }
]

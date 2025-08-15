from agents import function_tool, RunContextWrapper
from database import BOOK_DB
from pydantic import BaseModel

class UserContext(BaseModel):
    name: str
    member_id: str | None
    
@function_tool
def search_books(ctx:RunContextWrapper[UserContext], title:str) -> str :
    """Search if a book exists in the library."""
    for book in BOOK_DB: 
        if book["title"].strip().lower() == title.strip().lower():
            return f"'{book['title']}'  by {book['author']} is available in our catalog."
    return f"'{title}' is not in library."
    
@function_tool
def check_availability(ctx:RunContextWrapper[UserContext], title: str) -> str:
    """Check book availability (members only)"""
    user = ctx.context
    if not user.member_id:
        return "You must be a registred member to check availability."
    
    for book in BOOK_DB:
        if book["title"].strip().lower() == title.strip().lower():
            if book["copies"] > 0:
                return f"We have {book['copies']} copies of '{book['title']}' available."
            else:
                return f"'{book['title']}' is currently out of stock."
    return f"'{title}' is not in our library."    

@function_tool
def get_library_timings(ctx: RunContextWrapper[UserContext]) -> str:
    """Provide the library's opening and closing timings."""
    return (
        "Our library is open Monday to Friday from 9:00 AM to 7:00 PM, "
        "and Saturday from 10:00 AM to 4:00 PM. We are closed on Sundays."
    )

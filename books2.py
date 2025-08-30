from fastapi import FastAPI,Body
from pydantic import BaseModel,Field
from typing import Optional
from starlette import status

app= FastAPI()

Books =[

]


class Books:
  id: int
  title: str
  author: str
  description: str
  rating: int
  published_date: int

  def __init__(self,id,rating,author,description,published_date):
    self.id = id
    self.rating = rating
    self.author = author
    self.description = description
    self.rating = rating
    self.published_date = published_date

class BookRequest(BaseModel):
  id: Optional[int] = Field(description='ID is not needed on create', default=None)
  title: str = Field(min_length= 3)
  author: str = Field(min_length= 3)
  description: str = Field(min_length= 1,max_length = 100)
  rating: int = Field(gt =0 ,lt=6)
  published_date: int = Field(gt=1999, lt=2031)


BOOKS = [
    Book(1, 'Computer Science Pro', 'codingwithroby', 'A very nice book!', 5, 2030),
    Book(2, 'Be Fast with FastAPI', 'codingwithroby', 'A great book!', 5, 2030),
    Book(3, 'Master Endpoints', 'codingwithroby', 'A awesome book!', 5, 2029),
    Book(4, 'HP1', 'Author 1', 'Book Description', 2, 2028),
    Book(5, 'HP2', 'Author 2', 'Book Description', 3, 2027),
    Book(6, 'HP3', 'Author 3', 'Book Description', 1, 2026)
]


@app.get('/books', status=status.HTTP_200_OK)
async def read_books():
  return Books

@app.post('/create',  status_code=status.HTTP_201_CREATED)
async def create_books(book_req:BookRequest):
  new_book = Books(**book_req.dict())
  BOOKS.append(find_book_id(new_book))

def find_book_id(book: Books):
  book.id=1 if len(Books)==0 else Books[-1].id+1
  return Books


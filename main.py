from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List, Optional
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()

class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[float] = None
    summary: str

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

structured_model = model.with_structured_output(Movie)

para = input("Enter paragraph: ")

movie = structured_model.invoke(para)

print("\nExtracted Movie:")
print(movie)
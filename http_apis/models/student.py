from pydantic import BaseModel
from typing import List, Optional


class Student(BaseModel):
    name: str
    track: str
    semester: int
    courses: Optional[List[str]] = None

    def sayHello(self):
        print(f"Hello, I am {self.name} and I follow the {self.track} track")
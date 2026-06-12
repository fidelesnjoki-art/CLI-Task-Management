from datetime import datetime
from dateutil import parser

class Project:

    _id_counter = 1
    
    def __init__(self, title: str, description: str, due_date: str, user_id: int):
       
        self.id = Project._id_counter
        Project._id_counter += 1
        self.title = title
        self.description = description
        self.due_date = self._parse_date(due_date)
        self.user_id = user_id
        self.tasks = [] # Will store Task objects
    
    def _parse_date(self, date_str: str) -> datetime:
        try:
            return parser.parse(date_str)
        except (ValueError, parser.ParserError):
            raise ValueError(f"Invalid date format: {date_str}. Use YYYY-MM-DD")
    
    @property
    def due_date_str(self) -> str:
        return self.due_date.strftime("%Y-%m-%d")
    
    @property
    def is_overdue(self) -> bool:
        return datetime.now() > self.due_date
    
    def add_task(self, task):
        self.tasks.append(task)
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date_str,
            "user_id": self.user_id,
            "task_ids": [t.id if hasattr(t, 'id') else t for t in self.tasks]
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        project = cls(
            data["title"], 
            data["description"], 
            data["due_date"], 
            data["user_id"]
        )
        project.id = data["id"]
        Project._id_counter = max(Project._id_counter, data["id"] + 1)
        return project
    
    def __str__(self) -> str:
        status = "OVERDUE" if self.is_overdue else "Active"
        return f"Project {self.id}: {self.title} [{status}] Due {self.due_date_str}"
    
    def __repr__(self) -> str:
        return f"Project(id={self.id}, title='{self.title}', user_id={self.user_id})"
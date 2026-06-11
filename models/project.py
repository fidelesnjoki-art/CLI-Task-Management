"""
Project model for the Project Management CLI.
Each project belongs to one User and can have many Tasks.
"""
from datetime import datetime
from dateutil import parser

class Project:
    """Represents a project owned by a User.
    
    Implements relationships:
    - Many-to-one: Project -> User via user_id
    - One-to-many: Project -> Tasks via tasks list
    
    Class Attributes:
        _id_counter (int): Auto-incrementing ID for new projects
    
    Attributes:
        id (int): Unique project ID
        title (str): Project name
        description (str): Project details
        due_date (datetime): When project is due
        user_id (int): Foreign key to User.id
        tasks (list): List of Task objects
    """
    _id_counter = 1
    
    def __init__(self, title: str, description: str, due_date: str, user_id: int):
        """Initialize Project with auto ID and empty task list.
        
        Args:
            title: Project name
            description: Project details 
            due_date: Due date as string "YYYY-MM-DD"
            user_id: ID of the user who owns this project
            
        Raises:
            ValueError: If date format is invalid
        """
        self.id = Project._id_counter
        Project._id_counter += 1
        self.title = title
        self.description = description
        self.due_date = self._parse_date(due_date)
        self.user_id = user_id
        self.tasks = [] # Will store Task objects
    
    def _parse_date(self, date_str: str) -> datetime:
        """Convert string to datetime. Raises ValueError if invalid."""
        try:
            return parser.parse(date_str)
        except (ValueError, parser.ParserError):
            raise ValueError(f"Invalid date format: {date_str}. Use YYYY-MM-DD")
    
    @property
    def due_date_str(self) -> str:
        """Get due_date as YYYY-MM-DD string for CLI display."""
        return self.due_date.strftime("%Y-%m-%d")
    
    @property
    def is_overdue(self) -> bool:
        """Check if project is past due date."""
        return datetime.now() > self.due_date
    
    def add_task(self, task):
        """Add a task to this project's task list.
        
        Args:
            task: Task instance to add
        """
        self.tasks.append(task)
    
    def to_dict(self) -> dict:
        """Convert Project to dictionary for JSON serialization."""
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
        """Create Project instance from dictionary. Used when loading JSON."""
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
        """Human-readable string for CLI output."""
        status = "OVERDUE" if self.is_overdue else "Active"
        return f"Project {self.id}: {self.title} [{status}] Due {self.due_date_str}"
    
    def __repr__(self) -> str:
        return f"Project(id={self.id}, title='{self.title}', user_id={self.user_id})"
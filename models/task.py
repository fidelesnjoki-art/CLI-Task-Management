"""
Task model for the Project Management CLI.
Each task belongs to one Project and has a status.
"""

class Task:
    """Represents a task within a Project.
    
    Implements relationship:
    - Many-to-one: Task -> Project via project_id
    
    Class Attributes:
        _id_counter (int): Auto-incrementing ID for new tasks
        VALID_STATUSES (set): Allowed status values
    
    Attributes:
        id (int): Unique task ID
        title (str): Task name
        status (str): Current status - todo, doing, or done
        project_id (int): Foreign key to Project.id
    """
    _id_counter = 1
    VALID_STATUSES = {"todo", "doing", "done"}
    
    def __init__(self, title: str, project_id: int, status: str = "todo"):
        """Initialize Task with auto ID and default status.
        
        Args:
            title: Task name
            project_id: ID of the project this task belongs to
            status: Initial status. Defaults to 'todo'
            
        Raises:
            ValueError: If status is not todo/doing/done
        """
        self.id = Task._id_counter
        Task._id_counter += 1
        self.title = title
        self.project_id = project_id
        self.status = status # Uses the @status.setter for validation
    
    @property
    def status(self) -> str:
        """Get current task status."""
        return self._status
    
    @status.setter
    def status(self, value: str):
        """Set status with validation.
        
        Args:
            value: New status to set
            
        Raises:
            ValueError: If status not in VALID_STATUSES
        """
        if value not in self.VALID_STATUSES:
            raise ValueError(
                f"Status must be one of {self.VALID_STATUSES}, got '{value}'"
            )
        self._status = value
    
    def mark_complete(self):
        """Convenience method to mark task as done."""
        self.status = "done"
    
    def mark_in_progress(self):
        """Convenience method to mark task as doing."""
        self.status = "doing"
    
    def to_dict(self) -> dict:
        """Convert Task to dictionary for JSON serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "project_id": self.project_id
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Task instance from dictionary. Used when loading JSON."""
        task = cls(data["title"], data["project_id"], data["status"])
        task.id = data["id"]
        Task._id_counter = max(Task._id_counter, data["id"] + 1)
        return task
    
    def __str__(self) -> str:
        """Human-readable string for CLI output."""
        icon = {"todo": "[ ]", "doing": "[~]", "done": "[x]"}[self.status]
        return f"{icon} Task {self.id}: {self.title}"
    
    def __repr__(self) -> str:
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"
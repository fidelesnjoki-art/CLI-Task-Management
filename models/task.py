class Task:
    _id_counter = 1
    VALID_STATUSES = {"todo", "doing", "done"}
    
    def __init__(self, title: str, project_id: int, status: str = "todo"):
        self.id = Task._id_counter
        Task._id_counter += 1
        self.title = title
        self.project_id = project_id
        self.status = status # Uses the @status.setter for validation
    
    @property
    def status(self) -> str:
        return self._status
    
    @status.setter
    def status(self, value: str):
        
        if value not in self.VALID_STATUSES:
            raise ValueError(
                f"Status must be one of {self.VALID_STATUSES}, got '{value}'"
            )
        self._status = value
    
    def mark_complete(self):
        self.status = "done"
    
    def mark_in_progress(self):
        self.status = "doing"
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "project_id": self.project_id
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        task = cls(data["title"], data["project_id"], data["status"])
        task.id = data["id"]
        Task._id_counter = max(Task._id_counter, data["id"] + 1)
        return task
    
    def __str__(self) -> str:
        icon = {"todo": "[ ]", "doing": "[~]", "done": "[x]"}[self.status]
        return f"{icon} Task {self.id}: {self.title}"
    
    def __repr__(self) -> str:
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"
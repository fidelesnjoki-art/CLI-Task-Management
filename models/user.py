"""
User model for the Project Management CLI.
Handles user creation and relationships to projects.
"""

class Person:
    """Base class for inheritance requirement.
    
    Attributes:
        name (str): Person's full name
        email (str): Person's email address
    """
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email
    
    def __repr__(self) -> str:
        return f"Person(name='{self.name}', email='{self.email}')"


class User(Person):
    """Represents a system user who can own projects.
    
    Inherits from Person to demonstrate inheritance.
    Implements one-to-many relationship: User -> Projects
    
    Class Attributes:
        _id_counter (int): Auto-incrementing ID for new users
    
    Attributes:
        id (int): Unique user ID
        projects (list): List of Project IDs owned by user
    """
    _id_counter = 1
    
    def __init__(self, name: str, email: str):
        """Initialize User with auto ID and empty project list.
        
        Args:
            name: User's full name
            email: User's email address
            
        Raises:
            ValueError: If email is invalid
        """
        super().__init__(name, email)  # Call Person.__init__
        self.id = User._id_counter
        User._id_counter += 1
        self.projects = []  # Will store Project objects later
    
    @property
    def email(self) -> str:
        """Get user's email address."""
        return self._email
    
    @email.setter 
    def email(self, value: str):
        """Set email with validation.
        
        Args:
            value: Email to set
            
        Raises:
            ValueError: If email doesn't contain @
        """
        if "@" not in value or "." not in value:
            raise ValueError("Email must be valid format: user@domain.com")
        self._email = value
    
    def add_project(self, project):
        """Add a project to this user's project list.
        
        Args:
            project: Project instance to add
        """
        self.projects.append(project)
    
    def to_dict(self) -> dict:
        """Convert User to dictionary for JSON serialization.
        
        Returns:
            dict: User data safe for json.dump()
        """
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "project_ids": [p.id if hasattr(p, 'id') else p for p in self.projects]
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create User instance from dictionary. Used when loading JSON.
        
        Args:
            data: Dictionary from JSON file
            
        Returns:
            User: Reconstructed User instance
        """
        user = cls(data["name"], data["email"])
        user.id = data["id"]
        # Update counter so new IDs don't clash
        User._id_counter = max(User._id_counter, data["id"] + 1)
        return user
    
    def __str__(self) -> str:
        """Human-readable string for CLI output."""
        return f"User {self.id}: {self.name} <{self.email}>"
    
    def __repr__(self) -> str:
        return f"User(id={self.id}, name='{self.name}')"
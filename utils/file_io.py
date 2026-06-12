"""
File I/O utilities for the Project Management CLI.
Handles loading and saving data to data.json with error handling.
"""
import json
import os
from models.user import User
from models.project import Project
from models.task import Task

DATA_FILE = "data.json"

def load_data() -> dict:
    """Load all data from JSON file.
    
    Returns:
        dict: Dictionary with keys 'users', 'projects', 'tasks'.
              Each value is a list of model instances.
              Returns empty structure if file doesn't exist or is invalid.
    
    Note: Uses try-except to handle FileNotFoundError and JSONDecodeError
    as required by the summative lab rubric.
    """
    # Default empty structure
    data = {"users": [], "projects": [], "tasks": []}
    
    try:
        if not os.path.exists(DATA_FILE):
            return data
            
        with open(DATA_FILE, "r") as f:
            raw_data = json.load(f)
        
        # Reconstruct objects from dicts
        data["users"] = [User.from_dict(u) for u in raw_data.get("users", [])]
        data["projects"] = [Project.from_dict(p) for p in raw_data.get("projects", [])]
        data["tasks"] = [Task.from_dict(t) for t in raw_data.get("tasks", [])]
        
        # Re-link relationships after loading
        _relink_data(data)
        
    except FileNotFoundError:
        # First run - no data.json yet. Return empty.
        pass
    except json.JSONDecodeError:
        # Corrupted JSON. Start fresh but warn user later in CLI.
        print(f"Warning: {DATA_FILE} is corrupted. Starting with empty data.")
        pass
    except Exception as e:
        # Catch any other loading errors
        print(f"Error loading data: {e}. Starting with empty data.")
        pass
        
    return data

def save_data(data: dict):
    """Save all data to JSON file.
    
    Args:
        data: Dictionary with 'users', 'projects', 'tasks' keys containing 
              lists of model instances.
              
    Raises:
        IOError: If file cannot be written to disk.
    """
    try:
        # Convert all objects to dicts for JSON serialization
        raw_data = {
            "users": [u.to_dict() for u in data["users"]],
            "projects": [p.to_dict() for p in data["projects"]],
            "tasks": [t.to_dict() for t in data["tasks"]]
        }
        
        with open(DATA_FILE, "w") as f:
            json.dump(raw_data, f, indent=4)
            
    except IOError as e:
        print(f"Error: Could not save data to {DATA_FILE}. {e}")
        raise
    except Exception as e:
        print(f"Unexpected error saving data: {e}")
        raise

def _relink_data(data: dict):
    """Rebuild relationships after loading from JSON.
    
    JSON only stores IDs. This function populates the.projects and.tasks 
    lists on User and Project instances so the objects are fully linked.
    
    Args:
        data: Dict of loaded model instances to modify in-place.
    """
    # Build lookup dicts for O(1) access
    users_by_id = {u.id: u for u in data["users"]}
    projects_by_id = {p.id: p for p in data["projects"]}
    
    # Link tasks to projects
    for task in data["tasks"]:
        if task.project_id in projects_by_id:
            projects_by_id[task.project_id].tasks.append(task)
    
    # Link projects to users 
    for project in data["projects"]:
        if project.user_id in users_by_id:
            users_by_id[project.user_id].projects.append(project)
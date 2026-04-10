from .easy import task as easy_task
from .medium import task as medium_task
from .hard import task as hard_task

TASKS = {
    "easy": easy_task,
    "medium": medium_task,
    "hard": hard_task
}

def get_task(difficulty: str) -> dict:
    """Gets a task by difficulty, defaults to easy."""
    return TASKS.get(difficulty.lower(), easy_task)

def list_tasks() -> list:
    """Returns a list of available task difficulties."""
    return list(TASKS.keys())

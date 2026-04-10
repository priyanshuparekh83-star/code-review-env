from pydantic import BaseModel, Field
from typing import Dict, Any, Optional

class Observation(BaseModel):
    feedback: str = Field(description="Feedback or state description from the environment")
    files: Optional[Dict[str, str]] = Field(default=None, description="Current content of tracking files")
    test_results: Optional[Dict[str, Any]] = Field(default=None, description="Results from running tests dynamically")
    error_message: Optional[str] = Field(default=None, description="Error message if an action failed")
    progress_delta: Optional[float] = Field(default=0.0, description="Change in evaluation score since last action")
    current_score: Optional[float] = Field(default=0.0, description="Current evaluation quality score")

class Action(BaseModel):
    action_type: str = Field(description="Type of action: 'edit', 'submit', 'comment'")
    file_path: Optional[str] = Field(default=None, description="Path of the file to edit or review")
    content: Optional[str] = Field(default=None, description="New content for the file if editing")
    comment: Optional[str] = Field(default=None, description="Code review comment")
    explanation: Optional[str] = Field(default="", description="Detailed qualitative explanation of the root cause and bug fix logic.")
    
class Reward(BaseModel):
    score: float = Field(default=0.0, description="Reward score")
    reason: str = Field(default="", description="Reason for the reward")

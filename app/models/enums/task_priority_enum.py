from enum import Enum

class PriorityTask(str,Enum):
    LOW="low"
    MEDIUM="medium"
    HIGH="high"
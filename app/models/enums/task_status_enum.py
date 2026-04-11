from enum import Enum

class StatusTask(str,Enum):
    PENDING="pending"
    IN_PROGRESS="in_progress"
    DONE="done"
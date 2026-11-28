from datetime import datetime

class Task:
    def __init__(self, title, description, status="todo", author="User", id=None, created_at=None):
        self.id = id if id else str(int(datetime.now().timestamp()))
        self.title = title
        self.description = description
        self.status = status
        self.author = author
        self.created_at = created_at if created_at else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "author": self.author,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data.get("id"),
            title=data.get("title", "Без названия"),
            description=data.get("description", ""),
            status=data.get("status", "todo"),
            author=data.get("author", "User"),
            created_at=data.get("created_at")
        )
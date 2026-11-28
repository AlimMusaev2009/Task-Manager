from src.models import Task
from src.storage import StorageManager

class TaskManager:
    def __init__(self):
        self.storage = StorageManager()
        raw_data = self.storage.load()
        self.tasks = [Task.from_dict(item) for item in raw_data]

    def _save(self):
        data = [task.to_dict() for task in self.tasks]
        self.storage.save(data)

    def create_task(self, title, description):
        new_task = Task(title=title, description=description)
        self.tasks.append(new_task)
        self._save()
        return new_task

    def get_all_tasks(self):
        return self.tasks

    def delete_task(self, task_id):
        self.tasks = [t for t in self.tasks if t.id != task_id]
        self._save()

    def toggle_status(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.status = "done" if task.status == "todo" else "todo"
                self._save()
                return True
        return False

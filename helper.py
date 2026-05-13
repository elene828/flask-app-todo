from abc import ABC, abstractmethod

class Task:
    def __init__(self, content, is_urgent=False):
        self.content = content
        self.is_completed = False
        self.is_urgent = is_urgent

class StorageInterface(ABC):
    @abstractmethod
    def add_user(self, email): pass
    @abstractmethod
    def add_task(self, email, content, urgent): pass
    @abstractmethod
    def get_user_tasks(self, email, completed): pass

class MemoryStorage(StorageInterface):
    def __init__(self):
        super().__init__()
        self._users_data = {}

    def add_user(self, email):
        if email not in self._users_data:
            self._users_data[email] = []

    def add_task(self, email, content, urgent=False):
        if email in self._users_data and content.strip():
            new_task = Task(content, is_urgent=urgent)
            self._users_data[email].append(new_task)

    def get_user_tasks(self, email, completed=False):
        tasks = self._users_data.get(email, [])
        return [t for t in tasks if t.is_completed == completed]

    def toggle_task(self, email, index, list_type):
        active = self.get_user_tasks(email, completed=False)
        done = self.get_user_tasks(email, completed=True)
        target_list = active if list_type == 'active' else done
        if 0 <= index < len(target_list):
            target_list[index].is_completed = not target_list[index].is_completed
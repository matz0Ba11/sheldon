from datetime import datetime

class History:
    def __init__(self):
        self._items = []

    def add(self, entry: dict):
        entry = dict(entry)
        entry.setdefault("timestamp", datetime.now())
        self._items.append(entry)
        return len(self._items)

    def list(self):
        return list(self._items)

    def get(self, index: int):
        if index < 0 or index >= len(self._items):
            return None
        return self._items[index]

    def __len__(self):
        return len(self._items)

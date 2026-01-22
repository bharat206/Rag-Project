from collections import defaultdict
from typing import List, Dict


class ConversationMemory:
    """
    Simple in-memory conversation store (single-session or multi-session)
    """

    def __init__(self, max_turns: int = 5):
        self.store: Dict[str, List[Dict[str, str]]] = defaultdict(list)
        self.max_turns = max_turns

    def add(self, key: str, role: str, content: str):
        self.store[key].append({
            "role": role,
            "content": content
        })

        # keep last N turns
        if len(self.store[key]) > self.max_turns * 2:
            self.store[key] = self.store[key][-self.max_turns * 2 :]

    def get(self, key: str) -> List[Dict[str, str]]:
        return self.store.get(key, [])

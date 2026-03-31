import json
import os
from datetime import datetime

class MemoryEngine:
    def __init__(self, storage_file="memory.json"):
        self.storage_file = storage_file
        if not os.path.exists(self.storage_file):
            with open(self.storage_file, 'w', encoding='utf-8') as f:
                json.dump({"entries": []}, f)

    def load_all(self):
        try:
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return {"entries": []}

    def store(self, error, analysis):
        data = self.load_all()
        entry = {
            "error": error,
            "analysis": analysis,
            "timestamp": datetime.now().isoformat(),
            "error_type": analysis.get("error_type", "Unknown")
        }
        data["entries"].append(entry)
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)

    def clear(self):
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump({"entries": []}, f)

# Functions for context.py to import
def get_similar(error_text):
    return []

def get_patterns():
    return []
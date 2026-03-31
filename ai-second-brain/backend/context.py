from .memory import get_similar, get_patterns

class ContextAggregator:
    def __init__(self, memory_engine):
        self.memory = memory_engine

    def build(self, error, code_context="", language="Python"):
        similar_cases = get_similar(error)
        patterns = get_patterns()
        
        return {
            "error": error,
            "code": code_context,
            "language": language,
            "similar_cases": similar_cases,
            "known_patterns": patterns
        }
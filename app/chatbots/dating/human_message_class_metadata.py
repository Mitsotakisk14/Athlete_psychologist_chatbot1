class HumanMessageClassMetadata:
    def __init__(self, name: str, description: str, tolerance: int | None) -> None:
        self.name = name
        self.description = description
        self.tolerance = tolerance

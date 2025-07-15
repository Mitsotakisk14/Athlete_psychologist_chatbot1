class TraitMetadata:
    def __init__(self, trait_name: str, question_instructions: str, extraction_instructions: str) -> None:
        self.trait_name = trait_name
        self.question_instructions = question_instructions
        self.extraction_instructions = extraction_instructions

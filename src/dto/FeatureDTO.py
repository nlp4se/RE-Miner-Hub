from src.dto.LanguageModelDTO import LanguageModelDTO
from datetime import timedelta

class FeatureDTO:
    def __init__(self, features: list, languageModel: LanguageModelDTO, extraction_time: timedelta = None):
        self.features = features
        self.languageModel = languageModel
        self.extraction_time = extraction_time

    def to_dict(self):
        return {
            "extractionTime": self.extraction_time,
            "features": self.features,
            "languageModel": self.languageModel.to_dict() if self.languageModel is not None else None,
        }

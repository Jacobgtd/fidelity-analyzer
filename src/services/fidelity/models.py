
from pydantic import BaseModel, ConfigDict
from typing import List

class RawDatapoint(BaseModel):
    model_config = ConfigDict(extra='ignore')
    date: str
    hypo10KData: str
    period: str

class PointsWrapper(BaseModel):
    model_config = ConfigDict(extra='ignore')
    fund: List[RawDatapoint]

class DataWrapper(BaseModel):
    model_config = ConfigDict(extra='ignore')
    subjectAreaData: PointsWrapper

class APIResponseModel(BaseModel):
    model_config = ConfigDict(extra='ignore')
    hypo10k: DataWrapper

    
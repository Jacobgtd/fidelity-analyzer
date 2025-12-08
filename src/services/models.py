from pydantic import BaseModel
from typing import List

class MonTime(BaseModel):
    month: int
    year: int
    def toInt(self) -> int:
        return self.year * 12 + (self.month - 1)
    def increment(self):
        if self.month == 12:
            self.month = 1
            self.year += 1
        else:
            self.month += 1
class Datapoint(BaseModel):
    time: MonTime
    value: float

class Dataset():
    def __init__(self, name: str, datapoints: List[Datapoint] = [], weight: float = 1.0):
        self.name = name
        self.weight = weight
        self.datapoints = datapoints
    def normalize(self, year: int, month: int) -> str:
        value = None
        for datapoint in self.datapoints:
            if datapoint.time.year == year and datapoint.time.month == month:
                value = datapoint.value
                break
        if value is None or value == 0:
            return "error: cannot normalize dataset, missing or zero value at specified time"
        
        for datapoint in self.datapoints:
            datapoint.value /= value
        return ""
from services import models
from typing import List
from copy import deepcopy

class AnalysisDataset():
    def __init__(self, datasets: List[models.Dataset]):
        self.datasets = datasets
        self.combined = _getCombinedDatapoints(datasets)

def _getCombinedDatapoints(datasets: List[models.Dataset]) -> models.Dataset:

    copy = deepcopy(datasets)

    for dataset in copy:
        dataset.datapoints.sort(key=lambda dp: dp.time.toInt())

    minTime: models.MonTime = models.MonTime(month=12, year=9999)
    for dataset in copy:
        if len(dataset.datapoints) == 0:
            continue
        firstTime = dataset.datapoints[0].time
        if firstTime.toInt() < minTime.toInt():
            minTime = firstTime
    
    resultDataset: models.Dataset = models.Dataset(
        name="Combined Dataset",
        weight=0.0,
        datapoints=[]
    )
    moreData = True

    datasetsCount = len(copy)
    while moreData:
        totalPoints = 0
        totalValue = 0.0
        totalWeight = 0.0
        for dataset in copy:
            moreData = False

            if len(dataset.datapoints) == 0:
                moreData = False
                continue

            firstPoint = dataset.datapoints[0]

            if firstPoint.time.toInt() == minTime.toInt():

                totalPoints += 1
                totalValue += firstPoint.value*dataset.weight
                totalWeight += dataset.weight
                dataset.datapoints.pop(0)
                moreData = True

        if totalPoints != datasetsCount:
            continue
        
        resultDataset.datapoints.append(
            models.Datapoint(
                time=deepcopy(minTime),
                value=totalValue/totalWeight
         ))
        
        minTime.increment()
        
    return resultDataset
        
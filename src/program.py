from services import fidelity
from services import analytics
from typing import List
from services import models
from services import graphing

if __name__ == "__main__":

    datasetInfo: List[tuple[str, str, float]]
    datasetInfo = [
        ("FDGRX", "316200104", 5.0),
        ("FBGRX", "316389303", 1.0),
    ]

    datasets: List[models.Dataset] = []
    for name, id, weight in datasetInfo:
        err, data = fidelity.getData(name, id, weight)
        if err != "":
            print(f"Error fetching data: {err}")
            exit(1)

        err = data.normalize(2016, 1)
        if err != "":
            print(f"Error normalizing data: {err}")
            exit(1)

        datasets.append(data)


    analysisDataset = analytics.AnalysisDataset(datasets)

    datasets.append(analysisDataset.combined)

    graphing.plotDatasets(datasets)


import matplotlib.pyplot as plt
from services import models
from typing import List

def plotDatasets(datasets: List[models.Dataset]):
    """
    Plots a line graph for a list of Dataset objects.

    Args:
        datasets (List[Dataset]): List of Dataset objects to plot.
    """
    for dataset in datasets:
        times = [datapoint.time.toInt() for datapoint in dataset.datapoints]
        values = [datapoint.value for datapoint in dataset.datapoints]
        plt.plot(times, values, label=dataset.name)

    plt.xlabel('Time (YYYYMM)')
    plt.ylabel('Value')
    plt.title('Dataset Line Graph')
    plt.legend()
    plt.grid(True)
    plt.show()
import requests
from services import models
from typing import List
from services.fidelity import models as fidelity_models

URL = "https://fundresearch.fidelity.com/mutual-funds/api/v1/investments/{id}/hypo10k?funduniverse=retail&period=10YR"

def _getUrl(fund_id: str) -> str:
    return URL.format(id=fund_id)

def _responseToRawModel(response: requests.Response) -> tuple[str, List[fidelity_models.RawDatapoint]]:
    try:
        api_response = fidelity_models.APIResponseModel.model_validate(response.json())
        raw_points = api_response.hypo10k.subjectAreaData.fund
        return "", raw_points
    except Exception as e:
        return f"error parsing fidelity api response: {str(e)}", []

def _rawToDatapoints(raw_points: List[fidelity_models.RawDatapoint]) -> List[models.Datapoint]:
    datapoints: List[models.Datapoint] = []
    for raw_point in raw_points:
        try:
            date_parts = raw_point.date.split("/")
            year = int(date_parts[2])
            month = int(date_parts[0])
            value = float(raw_point.hypo10KData)
            datapoint = models.Datapoint(
                time=models.MonTime(
                    month=month,
                    year=year
                    ),
                value=value)
            datapoints.append(datapoint)
        except Exception:
            continue
    return datapoints

def getData(fund_name: str, fund_id: str, weight: float) -> tuple[str, models.Dataset]:
    url = _getUrl(fund_id)
    response = requests.get(url)

    responseDataset = models.Dataset(
        name=fund_name,
        weight=weight,
        datapoints=[]
    )

    if response.status_code != 200:
        return "error with upstream fidelity api", responseDataset
    
    err_msg, raw_points = _responseToRawModel(response)
    if err_msg:
        return err_msg, responseDataset
    
    responseDataset.datapoints = _rawToDatapoints(raw_points)

    return "", responseDataset
    




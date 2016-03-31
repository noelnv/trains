import contract
import requests


class Stations:
    """
        The stations endpoint returns a dictionary of type str -> dict, where the key is an ordinal String. This is
         painful and requires some massaging to make it usable.
    """
    def __init__(self):
        self.url = contract.STATIONS_ENDPOINT

    def stations_for_line(self, line):
        params = {
            contract.PARAM_TRAIN_LINE_ID: line,
            contract.PARAM_TRACKER_NUMBER: 0
        }

        response = requests.get(self.url, params)

        if response.status_code == 200:
            data = response.json()
            if data['success']:
                sortedStations = list()
                stations = data['stations']
                numItems = len(stations.keys())
                for i in range(numItems):
                    sortedStations.append(stations[str(i)])
                return sortedStations
            else:
                raise ValueError('Did not receive success response')
        else:
            raise ValueError('Did not receive 200 response.')



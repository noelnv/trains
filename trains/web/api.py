import time
import requests
import contract

RECEIVE_RESPONSE_NOT_200 = 'Did not receive 200 response.'


class StationsService:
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
                sorted_stations = list()
                stations = data['stations']
                num_items = len(stations.keys())
                for i in range(num_items):
                    sorted_stations.append(stations[str(i)])
                return sorted_stations
            else:
                raise ValueError('Did not receive success response')
        else:
            raise ValueError(RECEIVE_RESPONSE_NOT_200)




class TrainsService:

    def __init__(self):
        self.url = contract.TRAINS_ENDPOINT

    def trains_for_line_origin_destination(self, line, origin, destination):
        params = {
            contract.PARAM_LINE: line,
            contract.PARAM_ORIGIN: origin,
            contract.PARAM_DESTINATION: destination,
            contract.PARAM_CK: time.time()
        }

        response = requests.get(self.url, params)

        if response.status_code == 200:
            return response.json()
        else:
            raise ValueError(RECEIVE_RESPONSE_NOT_200)

import constants
from web.api import StationsService, TrainsService


class Station:
    def __init__(self, code, name):
        self.code = code
        self.name = name

    def __str__(self):
        return self.name + ' (' + self.code + ')'


class Line:
    def __init__(self, code, name):
        self.code = code
        self.name = name
        self.stations_service = StationsService()
        self.trains_service = TrainsService()

    def __str__(self):
        return self.name + ' (' + self.code + ')'

    def get_stations(self):
        stations_data = self.stations_service.stations_for_line(self.code)
        stations = list()
        for station_dict in stations_data:
            station = Station(station_dict['id'], station_dict['name'])
            stations.append(station)
        return stations




def get_lines():
    lines = list()
    for key, value in constants.LINES.iteritems():
        lines.append(Line(key, value))

    return lines


def get_line_for_code(code):
    for key, value in constants.LINES.iteritems():
        if key == code:
            return Line(key, value)
    raise ValueError('Invalid line code: ' + code)


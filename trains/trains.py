import constants
import time
import datetime
from web.api import StationsService, TrainsService

TRAIN_INFO_FORMAT = """
Train: %(trainNumber)s
Departs In: %(timeToDepart)s
Scheduled Departure: %(sdepart_time)s%(sdampm)s
Scheduled Arrival: %(sarrive_time)s%(saampm)s
Estimated Departure: %(edepart_time)s%(edampm)s
Estimated Arrival: %(earrive_time)s%(eaampm)s
Delayed: %(delayed)s
Delay Amount: %(delayAmount)s
Bikes Allowed: %(bikes)s
"""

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
        self.stations = list()

    def __str__(self):
        return self.name + ' (' + self.code + ')'

    def get_stations(self):
        if len(self.stations) < 1:
            stations_data = self.stations_service.stations_for_line(self.code)
            for station_dict in stations_data:
                station = Station(station_dict['id'], station_dict['name'])
                self.stations.append(station)
        return self.stations

    def get_station_for_code(self, code):
        stations = self.get_stations()
        for station in stations:
            if station.code == code:
                return station
        raise ValueError('Invalid station code: ' + code)

    def get_trains(self, origin, destination):
        data = self.trains_service.trains_for_line_origin_destination(self.code, origin.code, destination.code)
        keys = sorted(data)
        trains = list()
        for key in keys:
            value = data[key]
            if isinstance(value, dict):
                trains.append(Train(**value))
        return trains

    def get_next_train(self, origin, destination):
        trains = self.get_trains(origin, destination)
        if len(trains) > 0:
            return trains[0]


class Train:
    def __init__(self, **entries):
        self.estimated_dpt_time = None
        self.estDepartInTheAM = None
        self.estimated_arv_time = None
        self.estArriveInTheAM = None

        self.__dict__.update(entries)

    def __str__(self):
        data = {
            'trainNumber': self.train_num,
            'sdepart_time': self.scheduled_dpt_time,
            'sdampm': self.schDepartInTheAM,
            'sarrive_time': self.scheduled_arv_time,
            'saampm': self.schArriveInTheAM,
            'edepart_time': self.estimated_dpt_time,
            'edampm': self.estDepartInTheAM,
            'earrive_time': self.estimated_arv_time,
            'eaampm': self.estArriveInTheAM,
            'delayed': self.hasDelay,
            'bikes': self.bikesText,
            'delayAmount': self.get_delay_seconds(),
            'timeToDepart': format_time(self.get_time_until_departure())
        }
        return TRAIN_INFO_FORMAT % data

    def get_delay_seconds(self):
        if self.hasDelay:
            scheduled_time = convert_time(self.scheduled_dpt_time, self.schDepartInTheAM)
            estimated_time = convert_time(self.estimated_dpt_time, self.estDepartInTheAM)
            return estimated_time - scheduled_time
        return 0

    def get_time_until_departure(self):
        if self.hasDelay:
            depart_time = self.estimated_dpt_time
            am_pm = self.estDepartInTheAM
        else:
            depart_time = self.scheduled_dpt_time
            am_pm = self.schDepartInTheAM
        depart_epoch = convert_time(depart_time, am_pm)
        now = int(time.time())
        return depart_epoch - now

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

def convert_time(timestr, ampmstr):
    now = datetime.datetime.now()
    now_string = now.strftime('%d%m%Y')
    date_time = now_string + timestr + ampmstr
    pattern = '%d%m%Y%I:%M%p'
    epoch = int(time.mktime(time.strptime(date_time, pattern)))
    return epoch


def format_time(seconds):
    m, s = divmod(seconds, 60)
    h, m = divmod(m, 60)
    return "%d:%02d:%02d" % (h, m, s)




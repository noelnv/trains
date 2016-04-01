from trains.api import Stations, Trains
import json

def pretty(data):
    print json.dumps(data, sort_keys=True, indent=4)


# stations = Stations()
# data = stations.stations_for_line('UP-NW')
# print data

trains = Trains()
data = trains.trains_for_line_origin_destination('UP-NW', 'PALATINE', 'OTC')
pretty(data)







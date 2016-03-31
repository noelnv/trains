from trains.api import Stations
import json

def pretty(data):
    print json.dumps(data, sort_keys=True, indent=4)


stations = Stations()

data = stations.stations_for_line('UP-NW')
print data







PROTOCOL = 'https://'
BASE_URL = 'metrarail.com/content/metra/en/home/jcr:content/'

ENDPOINT_GET_TRAIN_DATA = 'trainTracker.get_train_data.json'
PARAM_LINE = 'line'
PARAM_ORIGIN = 'origin'
PARAM_DESTINATION = 'destination'
PARAM_CK = 'ck'

ENDPOINT_GET_STATIONS = 'trainTracker.get_stations_from_line.json'
PARAM_TRAIN_LINE_ID = 'trainLineId'
PARAM_TRACKER_NUMBER = 'trackerNumber'

# ?line=UP-NW&origin=PALATINE&destination=OTC&ck=1459389031978'
# ?trainLineId=UP-NW&trackerNumber=0'

STATIONS_ENDPOINT = PROTOCOL+BASE_URL+ENDPOINT_GET_STATIONS

TRAINS_ENDPOINT = PROTOCOL+BASE_URL+ENDPOINT_GET_TRAIN_DATA

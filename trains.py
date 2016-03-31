import requests


r = requests.get('http://metrarail.com/content/metra/en/home/jcr:content/trainTracker.get_train_data.json?line=UP-NW&origin=PALATINE&destination=OTC&ck=1459389031978')

print r.text

r = requests.get('http://metrarail.com/content/metra/en/home/jcr:content/trainTracker.get_stations_from_line.json?trainLineId=UP-NW&trackerNumber=0')
print r.text
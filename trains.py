from trains import trains
import json

def go():
    lines = trains.get_lines()

    print 'Welcome to Train Time.'
    for line in lines:
        print line

    line_code = raw_input('Enter your line code: ')

    my_line = trains.get_line_for_code(line_code)
    my_stations = my_line.get_stations()

    for station in my_stations:
        print station

    station_code = raw_input('Enter your origin station code: ')
    origin_station = my_line.get_station_for_code(station_code)

    station_code = raw_input('Enter your destination station code: ')
    destination_station = my_line.get_station_for_code(station_code)

    print str(origin_station) + ' -> ' + str(destination_station)

    my_train = my_line.get_next_train(origin_station, destination_station)

    print my_train

if __name__ == '__main__':
    go()

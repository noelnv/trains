from trains import trains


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

    station_code = raw_input('Enter your station code: ')
    print station_code



if __name__ == '__main__':
    go()

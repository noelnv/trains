# 🚆 Metra Train Tracker

A real-time command-line application for tracking Chicago Metra commuter trains. Built as a portfolio demonstration of API integration, object-oriented design, and interactive CLI development.

## ✨ Features

- **Real-time Train Data**: Fetches live schedule information from Metra's official API
- **Interactive CLI**: User-friendly command-line interface for selecting lines and stations
- **Comprehensive Train Info**: Displays scheduled vs. estimated times, delays, and bike availability
- **All Metra Lines**: Supports all 11 Metra train lines across the Chicago metropolitan area
- **Smart Time Formatting**: Calculates and displays time until departure in human-readable format

## 🏗️ Technical Highlights

### Architecture
- **Layered Design**: Clean separation between UI, business logic, and API layers
- **Object-Oriented Models**: Station, Line, and Train classes with encapsulated behavior
- **Service Pattern**: Dedicated API services for stations and train data
- **Error Handling**: Robust validation for user inputs and API responses

### API Integration
Integrates with Metra's train tracker endpoints:
- **Station Discovery**: Dynamically loads stations for each train line
- **Real-time Schedules**: Fetches live departure/arrival data between any two stations
- **Delay Tracking**: Calculates actual delays by comparing scheduled vs. estimated times

### Data Processing
- **Time Conversion**: Converts 12-hour time formats to Unix timestamps for calculations
- **Smart Sorting**: Orders trains chronologically for easy departure planning
- **Delay Calculation**: Computes delay amounts in seconds for accurate reporting

## 🚀 Quick Start

```bash
# Clone the repository
git clone <repository-url>
cd trains

# Install dependencies (Python 2.x required)
pip install requests

# Run the application
python trains.py
```

## 🎯 Usage Flow

1. **Select Train Line**: Choose from 11 available Metra lines (UP-N, BNSF, etc.)
2. **Choose Origin**: Pick your departure station from the line's stations
3. **Choose Destination**: Select your arrival station
4. **View Results**: See the next available train with complete schedule details

### Example Output
```
Train: 2157
Departs In: 0:12:34
Scheduled Departure: 8:15AM
Scheduled Arrival: 9:02AM
Estimated Departure: 8:18AM
Estimated Arrival: 9:05AM
Delayed: True
Delay Amount: 180
Bikes Allowed: Yes
```

## 🗺️ Supported Train Lines

- **UP-N**: Union Pacific North
- **MD-N**: Milwaukee District North  
- **NCS**: North Central Service
- **UP-NW**: Union Pacific Northwest
- **MD-W**: Milwaukee District West
- **UP-W**: Union Pacific West
- **BNSF**: BNSF Railway
- **HC**: Heritage Corridor
- **SWS**: Southwest Service
- **RI**: Rock Island District
- **ME**: Metra Electric District

## 🛠️ Technology Stack

- **Language**: Python 2.x
- **HTTP Client**: Requests library
- **API**: Metra Train Tracker API
- **Architecture**: Object-oriented with service layer pattern

## 💡 Code Highlights

### Clean Object Design
```python
class Train:
    def get_time_until_departure(self):
        if self.hasDelay:
            depart_time = self.estimated_dpt_time
        else:
            depart_time = self.scheduled_dpt_time
        return convert_time(depart_time) - time.time()
```

### Smart API Response Handling
```python
def stations_for_line(self, line):
    # Metra API returns dict with string indices - convert to sorted list
    stations = data['stations']
    num_items = len(stations.keys())
    for i in range(num_items):
        sorted_stations.append(stations[str(i)])
    return sorted_stations
```

## 🎓 Learning Outcomes

This project demonstrates:
- **API Integration**: Working with real-world REST APIs and handling response formats
- **User Experience**: Creating intuitive command-line interfaces
- **Data Modeling**: Designing classes that represent real-world entities
- **Time Handling**: Complex time calculations and formatting
- **Error Handling**: Graceful handling of user input and API failures

## 📝 Portfolio Context

Built as an experimental project to explore:
- Real-time data integration
- Command-line interface design
- Object-oriented programming patterns
- API client development

*Note: This is a Python 2 project created for learning purposes. Modern implementations would use Python 3.*
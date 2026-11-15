## Safer Roads



Raspberry Pi is going to be connected to 4 arduinos:
1. Transmitter - This is going to send the radio waves
2. Node Point Entry - This is going to detect cars which are entering
3. Node Point Exit - This is going to detect cars which are exiting
4. Sensor Point = This is going to detect light conditions, and water conditions aswell

All of these are going to be connected to a central raspberry pi

## Raspberry pi Setup
When the raspberry pi starts, it will start logging all data about the current vehicles in the current road. When a vehicle exits a road, the data about the selected vehicle is wiped. All data will not be stored, and will have a token as to when the data is invalid.

## Arduino Node Setup
the entry node will output this data
 {"RFID_CODE": ""}
## Road Conditions which affect safety

| # | Factor | Data Source | Measurement / Input | Description |
|---:|---|---|---|---|
| 1 | Vehicle type | Entry Node | Vehicle classification | Car, motorcycle, bus, truck, etc. |
| 2 | Driver ID | Entry Node | Unique driver identifier | Used to query the driver database. |
| 3 | Driver age | Database | Years | Age associated with the driver ID. |
| 4 | Driving experience | Database | Years | Number of years licensed. |
| 5 | Previous accidents | Database | Accident count | Historical accident records associated with the driver. |
| 6 | Previous traffic violations | Database | Violation count | Number of recorded traffic violations. |
| 7 | Previous speeding violations | Database | Violation count | Historical speeding offences. |
| 8 | Driving licence status | Database | Valid / Expired / Suspended | Whether the driver has a valid licence. |
| 9 | Vehicle inspection status | Database | Valid / Expired | Whether the vehicle has passed inspection. |
| 10 | Vehicle registration status | Database | Valid / Expired | Whether the vehicle is legally registered. |
| 11 | Entry timestamp | Entry Node | Unix timestamp | Time the vehicle enters the monitored section. |
| 12 | Exit timestamp | Exit Node | Unix timestamp | Time the vehicle exits the monitored section. |
| 13 | Travel duration | Entry + Exit | Seconds | Time taken to travel through the monitored section. |
| 14 | Average vehicle speed | Entry + Exit | km/h | Average speed calculated using distance and travel duration. |
| 15 | Vehicle count | Entry + Exit | Vehicles/hour | Number of vehicles passing through. |
| 16 | Vehicle spacing | Entry + Exit | Metres | Estimated distance between consecutive vehicles. |
| 17 | Traffic density | Roadside sensors | Vehicles/km | Number of vehicles per kilometre. |
| 18 | Instantaneous vehicle speed | Speed sensor | km/h | Speed measured at a particular location. |
| 19 | Speed variation | Multiple speed sensors | km/h | Difference in speeds between consecutive vehicles. |
| 20 | Vehicle acceleration | Roadside sensors | m/s² | Estimated acceleration or deceleration. |
| 21 | Road surface temperature | Temperature sensor | °C | Temperature of the road surface. |
| 22 | Ambient temperature | Temperature sensor | °C | Temperature of surrounding air. |
| 23 | Relative humidity | Humidity sensor | % | Moisture content of the surrounding air. |
| 24 | Rainfall intensity | Rain sensor | mm/hour | Amount of rainfall. |
| 25 | Road wetness | Road wetness sensor | 0–100% | Estimated amount of moisture on the road. |
| 26 | Water accumulation | Water-level sensor | mm | Depth of standing water on the road. |
| 27 | Flooding depth | Water-level sensor | mm | Depth of floodwater covering the road. |
| 28 | Wind speed | Anemometer | m/s | Speed of surrounding wind. |
| 29 | Wind direction | Wind direction sensor | Degrees | Direction from which wind is blowing. |
| 30 | Visibility distance | Visibility sensor | Metres | Estimated distance at which objects can be distinguished. |
| 31 | Atmospheric pressure | Barometric sensor | hPa | Atmospheric pressure. |
| 32 | Dust concentration | Particulate sensor | µg/m³ | Concentration of airborne particles. |
| 33 | PM2.5 concentration | Particulate sensor | µg/m³ | Fine particulate matter concentration. |
| 34 | PM10 concentration | Particulate sensor | µg/m³ | Coarse particulate matter concentration. |
| 35 | Ambient light intensity | Light sensor | Lux | Available natural and artificial lighting. |
| 36 | Road illumination | Light sensor | Lux | Illumination level directly above the roadway. |
| 37 | Road vibration | Accelerometer | m/s² | Vibration caused by road surface irregularities. [SOURCE](https://www.sciencedirect.com/science/article/pii/S0003687023001862) |
| 38 | Road surface roughness | Accelerometer / Profilometer | Roughness index | Estimated unevenness of the road. |
| 39 | Pothole detection | Roadside acoustic / vibration sensor | Events/km | Number of detected pothole-related events. |
| 40 | Road deformation | Displacement sensor | mm | Changes in road surface height. |
| 41 | Road slope | Inclinometer | Degrees | Gradient of the road. |
| 42 | Road curvature | Road survey data | Radius (m) | Radius of road bends. |
| 43 | Road width | Road survey data | Metres | Available road width. |
| 44 | Road drainage condition | Water-level / flow sensor | Flow rate | Effectiveness of road drainage. |
| 45 | Traffic signal status | Electrical sensor | Red / Amber / Green | Current traffic light state. |
| 46 | Streetlight functionality | Electrical sensor | On / Off / Fault | Whether streetlights are operating. |
| 47 | Streetlight intensity | Light sensor | Lux | Measured illumination from streetlights. |
| 48 | Roadside noise level | Sound level sensor | dB | Ambient noise level. |
| 49 | Traffic noise level | Sound level sensor | dB | Noise generated by surrounding traffic. |
| 50 | Pedestrian movement count | Pressure / infrared sensor | Pedestrians/hour | Number of pedestrians detected without cameras. |
| 51 | Cyclist movement count | Inductive / radar sensor | Cyclists/hour | Number of cyclists detected. |
| 52 | Motorcycle movement count | Inductive / radar sensor | Motorcycles/hour | Number of motorcycles detected. |
| 53 | Heavy vehicle movement count | Inductive / axle sensor | Vehicles/hour | Number of heavy vehicles detected. |
| 54 | Vehicle braking events | Acoustic / radar sensor | Events/hour | Estimated frequency of sudden braking. |
| 55 | Vehicle stopping frequency | Radar / magnetic sensor | Stops/hour | Frequency of vehicles stopping unexpectedly. |
| 56 | Road occupancy | Radar / magnetic sensor | Percentage | Percentage of road space occupied by vehicles. |
| 57 | Roadside vibration events | Vibration sensor | Events/hour | Unusual vibration events near the roadway. |
| 58 | Animal movement count | Non-camera infrared / ultrasonic sensor | Events/hour | Estimated animal movement near the road. |
| 59 | Emergency response time | Emergency services database | Minutes | Historical or estimated emergency response time. |
| 60 | Accident history | Traffic authority database | Accidents/km/year | Historical accident frequency for the road section. |
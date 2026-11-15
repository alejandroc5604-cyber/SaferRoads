# This file will be run by the raspberry pi 5, and will control all the nodes and the relay arduinos
import asyncio
import serial
import serial.tools.list_ports
import time
import json
import sys
from pick import pick
import random

BAUD_RATE = 9600
TESTING = True
"""
SOURCES TO CHECK
https://www.researchgate.net/publication/237299334_Relationship_of_Lane_Width_to_Safety_on_Urban_and_Suburban_Arterials

"""

class Road:

    def __init__(self, name):
        # These will be set in the following manners:
        self.Name = name
        self.CurrentDrivers = []
        # Road Type
        self.RoadLengthMeters : float
        self.RoadWidthMeters : float
        self.LaneWidthMeters: float
        self.LaneCount : int
        self.RoadSlope : float
        self.RoadCurvature : float
        self.IsOneWay : bool
        self.RoadType : str
        self.SpeedLimitKph : int
        self.AverageVehicleSpeedKph : float
        self.CurrentVehicleCount : int
        self.HeavyVehicleCount : int

        # Road surface 
        self.RoadSurfaceType : str
        self.RoadSurfaceRoughness : str
        self.RoadDeformation : float
        self.RoadWetness : float
        self.WaterAccumulation : float
        self.RoadVibrationHz : float
        self.RoadIlluminationScore : float
        self.RoadShoulderWidthMeters : float
        self.SpeedBumpsCount : int
        self.RoadPavementCondition : str
        self.RoadLaneVisibility : float

        # Traffic controls
        self.HasTrafficSignal : bool
        self.CurrentTrafficSignalState : bool
        self.TrafficSignalIsFunctional : bool
        self.TrafficSignalTimingSeconds : float
        self.PedestrianCrossingCount : int
        self.HasRoadSigns : bool
        self.RoadMarkingVisibility : float
        

        # Weather
        self.AmbientTemperatureCelsius : float
        self.RelativeHumidityPercent : int
        self.RainfallIntensityMmPerHour : float
        self.WindSpeedKph : float
        self.VisibilityDistanceMeters : float
        self.AtmosphericPressureHpa : float
        self.DustConcentration : float
        self.DustPM2_5Concentration : float
        self.DustPM10Concentration : float
        self.AmbientLightIntensityLux : float
        self.NoiseLevelDb : int
        self.EmergencyResponseTimeMinutes : float

        # History
        self.RoadAccidentRate : float
        self.RoadFatalityRate : float
        self.VehiclePassingRate : float
        



class Driver:


    def __init__(self, RFID):
        self.RFID = RFID
        self.CurrentRoad = ROAD.Name

        # Driver identity and experience
        self.DriverID : str
        self.Age : int
        self.Gender : str
        self.ExperienceYears : int
        self.LicenseStatus : str
        self.PassedInspection : bool

        # Driver behavior and history
        self.AccidentAmount : int
        self.TrafficViolations : int
        self.SpeedingViolations : int
        self.RecklessDrivingViolations : int
        self.FatigueLevel : int
        self.DistractionLevel : int
        self.ReactionTimeSeconds : int
        self.RiskScore : int

        # Vehicle details
        self.VehicleID : str
        self.VehicleType : str
        self.VehicleAgeYears : int
        self.VehicleSpeedKph : float
        self.BrakeCondition : str
        self.TireCondition : str
        self.HeadlightCondition : str
        self.VehicleWeightKg : float
        self.OccupantCount : int

        # Trip details
        self.EntryTime : float
        self.ExitTime : float
        self.TravelDuration : float
        self.TripDistanceMeters : float
        self.RouteDeviation : float
        self.DistanceFromVehicleAheadMeters : float
        self.VehicleFollowingDistanceMeters : float

class RoadSafetyCalculatorBasic:
    """

    """
    def __init__(self):
        self.warning = 0
        self.safe = 0
        self.dangerous = 0

        # deviation when testing values
        self.SingleLaneWidthOptimal = 3.69 # recommended 3.50 for mainly family cars, 3.75 for bigger cars https://www.sciencedirect.com/science/article/pii/S2046043023000837

        self.SingleLaneWidth_Weight = 1
    def NegativeDownGiveWeightedPenalty(self,OptimalValue, CurrentValue, Weight, safemin, warningmin):
        """Negative down means the value more dangerous the lower it gets"""
        if CurrentValue < OptimalValue:
            deviation = CurrentValue - OptimalValue
            penalty = Weight * min(100, (deviation / OptimalValue) ** 2 * 100)
            if penalty > safemin:
                self.safe += 1
            elif penalty > warningmin:
                self.warning += 1
            else:
                self.dangerous += 1
        else:
            self.safe += 1
    def CalculateRisk(self, _Road: Road, _Driver: Driver) -> float | None:
        #First check the lane width
        if _Road.IsOneWay:
            if float(_Road.LaneWidthMeters) < self.SingleLaneWidthOptimal:
                self.NegativeDownGiveWeightedPenalty( # check the Lande width for single lane 
                                                    self.SingleLaneWidthOptimal, _Road.LaneWidthMeters,
                                                    self.SingleLaneWidth_Weight, 0.95, 0.8)
            else:
                pass
                
        print("After checking everything:")
        print(f"    Safe:      {self.safe}")
        print(f"    Warnings:  {self.warning}")
        print(f"    Dangerous: {self.dangerous}")

                    
                

                



ROAD = Road("Ruaka Road")


def DriverUpdate(RadioPort:str):
    """This will update all users by sending the needed broadcasts to all users"""
    while True:
        if ROAD.CurrentDrivers != []:
            for driver in ROAD.CurrentDrivers:
                SendRadio(RadioPort, None, driver.RFID)


async def HandleEntryNode(arduino_port):
    """Handles the data for the entry node"""

    try:
        arduino = serial.Serial(port=arduino_port, baudrate=BAUD_RATE, timeout=1)
        time.sleep(2) 
        print(f"Connected to Arduino on {arduino_port}")

        while True:

            raw_response = arduino.readline()
            
            decoded_response = raw_response.decode('utf-8').rstrip()
            response = json.loads(decoded_response)
            print(f"Response: {response}")
            

    except serial.SerialException as e:
        print(f"Error connecting to serial port: {e}")

    finally:
        # Always close the port when done to release it for other applications
        if 'arduino' in locals() and arduino.is_open:
            arduino.close()
            print("Serial port closed.")


def SendRadio(arduino_port, probablity_score, RFID_target):
    '''send the needed json to the arduino, and wait for the confirmation the data has been sent.'''
    pass

async def main(EntryNodePort, ExitNodePort, RadioPort):
    async with asyncio.TaskGroup() as tg:
        EntryNodeTask = tg.create_task(HandleEntryNode(EntryNodePort))
        ExitNodeTask = tg.create_task(HandleExitNode(ExitNodePort))
        DriverUpdateTask = tg.create_task(DriverUpdate(RadioPort))
    

async def HandleExitNode(arduino_port):
    """Handles the data for the exit node"""
    while True:
        pass


if __name__ == "__main__":
    
    
    ports = serial.tools.list_ports.comports()
    available_ports = []
    for port in ports:
        if port.description != "n/a" or port.hwid != "n/a":
            available_ports.append(port)
    if (not TESTING) and len(available_ports) < 3:
        sys.exit("Lacking connected arduinos")

    EntryNodePort, index = pick(available_ports, "Select the entry node Arduino", indicator="=>")
    ExitNodePort, index = pick(available_ports, "Select the exit node Arduino", indicator="=>")
    RadioPort, index = pick(available_ports, "Select the radio communications Arduino", indicator="=>")
    SensorPort, index = pick(available_ports, "Select the arduino which is going to provide the sensor data", indicator="=>")
    asyncio.run(main(EntryNodePort, ExitNodePort, RadioPort))


    
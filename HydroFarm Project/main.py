import time
import random       #This is to simulate sensor readings for now
import csv

from pandas import Timestamp

print("===========HydroFarm Project=============\n")

#This creates a file with fake sensor readings
def created_simulated_csv (filename, num_rows = 10):
    with open(filename, mode = 'w', newline = '') as file:
        fieldnames = ['Timestamp', 'Temperature', 'Humidity', 'Light']
        writer = csv.DictWriter(file, fieldnames = fieldnames)
        writer.writeheader()

#This for loop will iterate 10 times reading the random values each time
        for i in range(num_rows):
            timestamp = time.strftime('%y-%m-%d %H:%M:%S')
            temperature = round(random.uniform(18, 35), 1)
            humidity = round(random.uniform(0, 100), 1)
            light = random.randint(0, 100)

            writer.writerow({
                'Timestamp': timestamp,
                'Temperature': temperature,
                'Humidity': humidity,
                'Light': light
            })

#This function waits 2 seconds before reading the next row
            time.sleep(2)



#This function reads each row and decides what to do
def process_sensor_data (filename):
    with open(filename, mode = 'r') as file:
        reader = csv.DictReader(file)

        for row in reader:
         Timestamp = row['timestamp']
         Temperature = row['temperature']
         Humidity = row['humidity']
         Light = row['light']

    #print values
    print(f"\n[Timestamp: {Timestamp}]")
    print(f"Temperature: {Temperature}°C")
    print(f"Humidity: {Humidity}%")
    print(f"Light: {Light} lux")


#This the logic where we read the different temperatures and display the appropriate message

#1. Temperature Check
    if temperature > 30:
        print("Temperature is too hot, turn on cooling fan.")
    elif(temperature < 20):
        print("Temperature is too cold, turn on heater.")
    else:
        print("Temperature is OK")


#2. Humidity Check
    if humidity < 40:
        print("Humidity is too low, Turning ON water pump.")
    elif humidity > 80:
        print("Humidity is too high, Turning OFF water pump.")
    else:
        print("Humidity is in range")

#Light Sensor Check
    if light < 300:
        print("Lighting is too low, Turning ON grow lights (LED).")
    elif light > 900:
        print("Lighting is too bright, Dimming the LED.")
    else:
        print("Lighting is OK")

#Simulate time delay
time.sleep(2)
filename = 'sensor_data.csv'
created_simulated_csv(filename, num_rows = 10)
process_sensor_data(filename)





🌱 HydroFarm Project

The HydroFarm Project is a Python-based simulation for monitoring environmental conditions in a hydroponic farming system. It generates fake sensor readings for temperature, humidity, and light intensity, saves them in a CSV file, and then processes the data to provide insights and recommendations for maintaining optimal plant growth conditions.

📌 Features

Simulated Sensor Data

Generates random readings for Temperature (°C), Humidity (%), and Light (lux).

Stores sensor data in a CSV file with timestamps.

Automated Data Processing

Reads the generated sensor data.

Applies logic to determine whether environmental conditions are too high, too low, or optimal.

Provides real-time recommendations for farm adjustments:

Turn on/off heater

Activate/deactivate water pump

Adjust LED grow lights

Time Simulation

Includes delays between readings to mimic real-world sensor intervals.

📂 Project Structure
HydroFarm/
│── hydrofarm.py        # Main script (your provided code)
│── sensor_data.csv     # Auto-generated file with sensor readings
│── README.md           # Project documentation

⚙️ How It Works

Generate Sensor Data

created_simulated_csv('sensor_data.csv', num_rows=10)


Creates a CSV file with fake readings (10 rows by default).

Each row includes Timestamp, Temperature, Humidity, and Light.

Process Sensor Data

process_sensor_data('sensor_data.csv')


Reads the CSV data row by row.

Prints values and gives recommendations:

Temperature

Too hot (> 30°C) → Turn on cooling fan.

Too cold (< 20°C) → Turn on heater.

Otherwise → OK.

Humidity

Too low (< 40%) → Turn on water pump.

Too high (> 80%) → Turn off water pump.

Otherwise → OK.

Light

Too low (< 300 lux) → Turn on grow lights.

Too high (> 900 lux) → Dim the lights.

Otherwise → OK.

▶️ Usage

Clone the project or copy the script:

git clone https://github.com/yourusername/HydroFarm.git
cd HydroFarm


Run the script:

python hydrofarm.py


Check the output in your terminal for condition updates.

The generated sensor data can be found in sensor_data.csv.

🛠 Requirements

Python 3.x

Libraries:

time (built-in)

random (built-in)

csv (built-in)

pandas (optional, only used for Timestamp import)

⚠️ Note: Currently, pandas.Timestamp is imported but not used.

🚀 Future Improvements

Real sensor integration with Arduino or Raspberry Pi.

Data visualization using Matplotlib or Node-RED dashboard.

Cloud storage of sensor data for remote monitoring.

Machine learning for predictive farm automation.

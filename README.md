# Option 2: Air-Gapped (Fully Offline) Architecture

This demonstration features a fully local, air-gapped setup using a Python Virtual Sensor, a local Mosquitto MQTT broker, and a local Spring Boot backend processor.

## 1. Setup Local MQTT Broker (Eclipse Mosquitto)
You need a local MQTT broker running on `localhost:1883`.
- **macOS**: Install using Homebrew: `brew install mosquitto`. Start it with: `/usr/local/sbin/mosquitto -c /usr/local/etc/mosquitto/mosquitto.conf` or `brew services start mosquitto`.
- **Windows**: Download the Mosquitto installer from `mosquitto.org/download/`. Install, and run `mosquitto -v` from the installation directory in Command Prompt.

## 2. Setup the Virtual Hardware (Python)
1. Open a terminal and navigate to the `sensor` folder.
2. Install the required Python library:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the virtual sensor GUI:
   ```bash
   python virtual_sensor.py
   ```
4. A small window with a slider should appear. The status should indicate "MQTT: Connected". Leave this running.

## 3. Setup the Spring Boot Backend Processor
1. Open a new terminal and navigate to the `backend` folder.
2. Run the following command to start the Spring Boot application:
   ```bash
   mvn spring-boot:run
   ```
3. You should see logs indicating successful connection to `tcp://localhost:1883` and Spring starting up successfully.

## 4. The Demonstration
1. Bring the Python Virtual Sensor GUI and your terminal window running the Spring Boot application side-by-side.
2. Drag the slider on the Python GUI to simulate pressure changes.
3. Observe the live stream of data printing in the Spring Boot console.
4. Drag the slider so the pressure exceeds **85**.
5. The Spring Boot application will instantly trigger a highly visible, multi-line `CRITICAL ANOMALY DETECTED` warning in the console.

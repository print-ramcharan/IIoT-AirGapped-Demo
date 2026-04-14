import tkinter as tk
from tkinter import ttk
import paho.mqtt.client as mqtt
import json
import time

# MQTT Configuration
BROKER = "localhost"
PORT = 1883
TOPIC = "iiot/demo/pressure_local"

# Initialize MQTT Client
client = mqtt.Client()

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to Mosquitto MQTT Broker successfully!")
        status_label.config(text="MQTT: Connected", foreground="green")
    else:
        print(f"Failed to connect, return code {rc}")
        status_label.config(text=f"MQTT Error: Code {rc}", foreground="red")

client.on_connect = on_connect

# Try to connect, don't crash if broker is missing initially
try:
    client.connect(BROKER, PORT, 60)
    client.loop_start()
except Exception as e:
    print(f"Connection failed: {e}")

def on_slider_change(event):
    pressure = int(slider.get())
    value_label.config(text=f"Current Pressure: {pressure}")
    
    # Construct JSON payload
    payload = json.dumps({"pressure": pressure})
    
    # Publish to local broker
    try:
        client.publish(TOPIC, payload)
        print(f"Published to {TOPIC}: {payload}")
    except Exception as e:
        print(f"Publish failed: {e}")

# Setup Tkinter GUI
root = tk.Tk()
root.title("IIoT Virtual Sensor (Air-Gapped)")
root.geometry("400x250")
root.resizable(False, False)

# Main frame
frame = ttk.Frame(root, padding="20")
frame.pack(fill=tk.BOTH, expand=True)

# Title label
title_label = ttk.Label(frame, text="Virtual Pressure Sensor", font=("Helvetica", 16, "bold"))
title_label.pack(pady=10)

# Status Label
status_label = ttk.Label(frame, text="MQTT: Connecting...", font=("Helvetica", 10), foreground="orange")
status_label.pack(pady=5)

# Value Label
value_label = ttk.Label(frame, text="Current Pressure: 0", font=("Helvetica", 14))
value_label.pack(pady=10)

# Slider
slider = ttk.Scale(frame, from_=0, to=100, orient=tk.HORIZONTAL, command=on_slider_change, length=300)
slider.pack(pady=10)

root.protocol("WM_DELETE_WINDOW", lambda: (client.disconnect(), root.destroy()))
root.mainloop()

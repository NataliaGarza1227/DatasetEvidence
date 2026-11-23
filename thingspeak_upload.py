import serial
import requests
import time
import os

# ── CHANGE THESE ──────────────────────────────────────────
PORT     = "/dev/tty.usbmodem1051DB2D86D42"  
BAUD     = 115200
API_KEY  = "AL0O3E62TZRJ4Y42"       
SESSION  = "s05"                     
ELECTRODE = "gel"
# ──────────────────────────────────────────────────────────

THINGSPEAK_URL = "https://api.thingspeak.com/update"

print("Connecting to Arduino...")

with serial.Serial(PORT, BAUD, timeout=1) as ser:
    ser.readline()  # skip header
    print("Connected! Uploading to ThingSpeak...")
    
    while True:
        line = ser.readline().decode("utf-8").strip()
        if "," in line:
            timestamp, prediction = line.split(",")
            
            payload = {
                "api_key":  API_KEY,
                "field1":   prediction,    # movement or rest
                "field2":   timestamp,     # timestamp_ms
                "field3":   SESSION,       # session number
                "field4":   ELECTRODE      # electrode type
            }
            
            response = requests.post(THINGSPEAK_URL, data=payload)
            
            if response.text != "0":
                print(f"✓ Uploaded: {prediction} at {timestamp}ms")
            else:
                print("✗ Upload failed")
            
            time.sleep(15)  # ThingSpeak free tier limit — 1 update per 15s
# 🚗 AI Car Dashboard

Real-time sensor data visualization dashboard for AI-powered cars.

## ⚠️ IMPORTANT: How to Run

### Step 1: Create Virtual Environment
```bash
python -m venv venv
```

### Step 2: Activate Virtual Environment
```bash
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Flask Server (NOT npm run dev!)
```bash
python app.py
```

### Step 5: Open Dashboard
```
http://localhost:5000
```

---

## 🔌 Sensor Integration

### Expected Data Format
Send POST request to `http://localhost:5000/sensor_data`

```json
{
    "accel_x": 0.512,
    "accel_y": -0.234,
    "accel_z": 9.806,
    "gyro_x": 12.5,
    "gyro_y": -3.2,
    "gyro_z": 0.8
}
```

### ESP32 Example Code
```cpp
#include <WiFi.h>
#include <HTTPClient.h>
#include <MPU6050.h>

const char* ssid = "Your_WiFi";
const char* password = "Your_Password";
const char* serverUrl = "http://192.168.1.X:5000/sensor_data";

MPU6050 mpu;

void setup() {
    Serial.begin(115200);
    WiFi.begin(ssid, password);
    Wire.begin();
    mpu.initialize();
}

void loop() {
    if (WiFi.status() == WL_CONNECTED) {
        HTTPClient http;
        http.begin(serverUrl);
        http.addHeader("Content-Type", "application/json");
        
        int16_t ax, ay, az, gx, gy, gz;
        mpu.getMotion6(&ax, &ay, &az, &gx, &gy, &gz);
        
        String json = "{\"accel_x\":" + String(ax/16384.0*9.81) +
                      ",\"accel_y\":" + String(ay/16384.0*9.81) +
                      ",\"accel_z\":" + String(az/16384.0*9.81) +
                      ",\"gyro_x\":" + String(gx/131.0) +
                      ",\"gyro_y\":" + String(gy/131.0) +
                      ",\"gyro_z\":" + String(gz/131.0) + "}";
        
        http.POST(json);
        http.end();
    }
    delay(50);
}
```

### cURL Test
```bash
curl -X POST http://localhost:5000/sensor_data \
  -H "Content-Type: application/json" \
  -d '{"accel_x": 0.5, "accel_y": -0.3, "accel_z": 9.8, "gyro_x": 10, "gyro_y": -5, "gyro_z": 2}'
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Main dashboard page |
| GET | `/sensor_data` | Get latest sensor readings |
| POST | `/sensor_data` | Receive and broadcast sensor data |

---

## 🎨 Dashboard Features

- **Real-time WebSocket updates** - Data updates instantly
- **Line charts** - Last 50 data points with smooth animation
- **Camera feed** - Enter ESP32 stream URL
- **Connection status** - Green = connected, Red = disconnected

---

## 🔧 Troubleshooting

### White Screen?
- Make sure you're running `python app.py` NOT `npm run dev`
- Open http://localhost:5000 not http://localhost:5173

### Red "Disconnected" Status?
- Flask server is not running
- Start with: `python app.py`

### No Data Appearing?
- Send POST request to `/sensor_data` with valid JSON
- Check browser console (F12) for errors

"""
Test script for AI Car Dashboard
Sends mock sensor data to the Flask server
"""

import requests
import json
import time
import random
import sys

SERVER_URL = "http://localhost:5000"

def send_sensor_data(accel_x, accel_y, accel_z, gyro_x, gyro_y, gyro_z):
    """Send sensor data to Flask server"""
    data = {
        "accel_x": accel_x,
        "accel_y": accel_y,
        "accel_z": accel_z,
        "gyro_x": gyro_x,
        "gyro_y": gyro_y,
        "gyro_z": gyro_z
    }
    
    try:
        response = requests.post(
            f"{SERVER_URL}/sensor_data",
            json=data,
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        return response.status_code == 200
    except requests.exceptions.ConnectionError:
        print("❌ Error: Cannot connect to Flask server")
        print("   Make sure the server is running: python app.py")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def get_latest_data():
    """Get latest sensor data from server"""
    try:
        response = requests.get(f"{SERVER_URL}/sensor_data", timeout=5)
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return None

def test_server():
    """Test if server is running"""
    try:
        response = requests.get(SERVER_URL, timeout=5)
        return response.status_code == 200
    except:
        return False

def run_simulation(duration=60, interval=0.1):
    """Run a simulation sending random sensor data"""
    print("\n" + "=" * 50)
    print("🎮 Running Sensor Simulation")
    print("=" * 50)
    print(f"📡 Server: {SERVER_URL}")
    print(f"⏱ Duration: {duration} seconds")
    print(f"🔄 Interval: {interval} seconds")
    print("=" * 50 + "\n")
    
    start_time = time.time()
    count = 0
    
    try:
        while time.time() - start_time < duration:
            # Generate realistic sensor values
            accel_x = random.uniform(-2, 2)
            accel_y = random.uniform(-2, 2)
            accel_z = random.uniform(-1, 3)  # Gravity effect
            
            gyro_x = random.uniform(-180, 180)
            gyro_y = random.uniform(-180, 180)
            gyro_z = random.uniform(-180, 180)
            
            if send_sensor_data(accel_x, accel_y, accel_z, gyro_x, gyro_y, gyro_z):
                count += 1
                print(f"✓ Sent #{count}: Accel({accel_x:.3f}, {accel_y:.3f}, {accel_z:.3f}) | "
                      f"Gyro({gyro_x:.1f}, {gyro_y:.1f}, {gyro_z:.1f})")
            else:
                print("❌ Failed to send data")
                break
            
            time.sleep(interval)
            
    except KeyboardInterrupt:
        print("\n\n⏹ Simulation stopped by user")
    
    print(f"\n{'=' * 50}")
    print(f"✅ Simulation complete! Sent {count} data points")
    print(f"🌐 View dashboard at: {SERVER_URL}")
    print(f"{'=' * 50}\n")

def main():
    print("=" * 50)
    print("🧪 AI Car Dashboard Test Script")
    print("=" * 50)
    
    # Check server
    print("\n📡 Checking server connection...")
    if not test_server():
        print(f"\n❌ Cannot connect to {SERVER_URL}")
        print("\n🔧 Start the Flask server first:")
        print("   1. Open a new terminal")
        print("   2. Activate virtual environment: venv\\Scripts\\activate")
        print("   3. Run: python app.py")
        print("   4. Then run this test script in another terminal")
        sys.exit(1)
    
    print(f"✓ Server is running at {SERVER_URL}")
    
    # Get latest data
    print("\n📊 Fetching latest sensor data...")
    data = get_latest_data()
    if data:
        print(f"✓ Current values:")
        print(f"   Accelerometer: X={data['accel_x']:.3f}, Y={data['accel_y']:.3f}, Z={data['accel_z']:.3f}")
        print(f"   Gyroscope:     X={data['gyro_x']:.3f}, Y={data['gyro_y']:.3f}, Z={data['gyro_z']:.3f}")
    else:
        print("   No data available yet")
    
    # Run simulation
    print("\n" + "-" * 50)
    response = input("🎮 Start sensor simulation? (y/n): ").strip().lower()
    if response == 'y':
        try:
            duration = int(input("   Duration (seconds) [60]: ") or "60")
            interval = float(input("   Interval (seconds) [0.1]: ") or "0.1")
            run_simulation(duration, interval)
        except ValueError:
            print("❌ Invalid input. Running with defaults...")
            run_simulation()
    else:
        print("\n👋 To test manually, POST to http://localhost:5000/sensor_data")
        print("   Example:")
        print('   {"accel_x": 0.5, "accel_y": 0.3, "accel_z": 1.0, "gyro_x": 10, "gyro_y": 20, "gyro_z": 30}')

if __name__ == '__main__':
    main()

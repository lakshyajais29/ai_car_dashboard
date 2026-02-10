"""
AI Car Dashboard - Flask Backend Server
Real-time sensor data visualization with WebSocket support
"""

from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
from flask_cors import CORS
import json

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'ai-car-dashboard-secret-key'
app.config['TEMPLATES_AUTO_RELOAD'] = True

# Enable CORS for all routes
CORS(app, resources={r"/*": {"origins": "*"}})

# Initialize SocketIO
socketio = SocketIO(
    app, 
    cors_allowed_origins="*",
    async_mode='eventlet',
    ping_timeout=30,
    ping_interval=10
)

# Store latest sensor data
latest_sensor_data = {
    "accel_x": 0.0,
    "accel_y": 0.0,
    "accel_z": 0.0,
    "gyro_x": 0.0,
    "gyro_y": 0.0,
    "gyro_z": 0.0
}


@app.route('/')
def index():
    """Serve the main dashboard page"""
    return render_template('dashboard.html')


@app.route('/sensor_data', methods=['POST'])
def receive_sensor_data():
    """
    POST endpoint to receive sensor data from Arduino/ESP32
    Expected JSON format:
    {
        "accel_x": float,
        "accel_y": float,
        "accel_z": float,
        "gyro_x": float,
        "gyro_y": float,
        "gyro_z": float
    }
    """
    global latest_sensor_data
    
    try:
        data = request.get_json()
        
        if data is None:
            return jsonify({"error": "No JSON data provided"}), 400
        
        required_fields = ['accel_x', 'accel_y', 'accel_z', 'gyro_x', 'gyro_y', 'gyro_z']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing field: {field}"}), 400
        
        # Update latest sensor data
        latest_sensor_data = {
            "accel_x": float(data['accel_x']),
            "accel_y": float(data['accel_y']),
            "accel_z": float(data['accel_z']),
            "gyro_x": float(data['gyro_x']),
            "gyro_y": float(data['gyro_y']),
            "gyro_z": float(data['gyro_z'])
        }
        
        # Print received data to console
        print(f"📊 Sensor: Accel({latest_sensor_data['accel_x']:.3f}, {latest_sensor_data['accel_y']:.3f}, {latest_sensor_data['accel_z']:.3f}) | "
              f"Gyro({latest_sensor_data['gyro_x']:.3f}, {latest_sensor_data['gyro_y']:.3f}, {latest_sensor_data['gyro_z']:.3f})")
        
        # Broadcast data to all connected clients via WebSocket
        socketio.emit('sensor_update', latest_sensor_data)
        
        return jsonify({
            "status": "success",
            "message": "Sensor data received and broadcasted",
            "data": latest_sensor_data
        }), 200
        
    except ValueError as e:
        return jsonify({"error": f"Invalid data format: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500


@app.route('/sensor_data', methods=['GET'])
def get_latest_sensor_data():
    """GET endpoint to retrieve the latest sensor data"""
    return jsonify(latest_sensor_data), 200


@socketio.on('connect')
def handle_connect():
    """Handle client WebSocket connection"""
    print(f"🔌 Client connected: {request.sid}")
    # Send current data to newly connected client
    emit('sensor_update', latest_sensor_data)


@socketio.on('disconnect')
def handle_disconnect():
    """Handle client WebSocket disconnection"""
    print(f"🔌 Client disconnected: {request.sid}")


@socketio.on('request_data')
def handle_data_request():
    """Handle client request for current sensor data"""
    emit('sensor_update', latest_sensor_data)


if __name__ == '__main__':
    print("=" * 60)
    print("🚀 AI Car Dashboard Server Starting...")
    print("=" * 60)
    print("🌐 Dashboard URL: http://localhost:5000")
    print("📡 SocketIO enabled for real-time updates")
    print("📬 POST sensor data to: http://localhost:5000/sensor_data")
    print("=" * 60)
    
    # Run Flask-SocketIO server
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)

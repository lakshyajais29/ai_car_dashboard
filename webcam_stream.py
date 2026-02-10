from flask import Flask, Response
import cv2

app = Flask(__name__)

# Open default camera (0). Change index if you have multiple cameras.
cap = cv2.VideoCapture(0)

def gen_frames():
    while True:
        success, frame = cap.read()
        if not success:
            continue
        # Encode frame as JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            continue
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')


@app.route('/stream')
def stream():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == '__main__':
    print('Starting local webcam MJPEG streamer on http://0.0.0.0:8080/stream')
    app.run(host='0.0.0.0', port=8080)

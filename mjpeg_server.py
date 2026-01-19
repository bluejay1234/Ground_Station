import cv2
from flask import Flask, Response

# TODO: http://localhost:8080/stream.mjpeg 
# This ^^^ is the link where we can see the images streamed
# cloudflared tunnel --url http://localhost:8080/stream.mjpeg 



app = Flask(__name__)

# Open webcam (0 = default camera)
camera = cv2.VideoCapture(0)

# Try to request higher FPS (not guaranteed)
camera.set(cv2.CAP_PROP_FPS, 60)
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

def generate_frames():
    while True:
        success, frame = camera.read()
        if not success:
            break

        # Encode frame as JPEG
        ret, buffer = cv2.imencode('.jpg', frame, [
            cv2.IMWRITE_JPEG_QUALITY, 80
        ])
        frame_bytes = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' +
            frame_bytes +
            b'\r\n'
        )

@app.route('/stream.mjpeg')
def stream():
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, threaded=True)

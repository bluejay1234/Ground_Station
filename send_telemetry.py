import time
import base64
import random
from io import BytesIO
from datetime import datetime
import cv2
import base64
from PIL import Image
from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS
from api_token import API_TOKEN



def main():

    # Configuration (Use the details from your InfluxDB setup)
    token = API_TOKEN
    org = "b222f5ecfa84e28f"
    bucket = "Senior_Design_Bucket"
    url = "https://us-east-1-1.aws.cloud2.influxdata.com"

    client = InfluxDBClient(url=url, token=token, org=org)
    write_api = client.write_api(write_options=SYNCHRONOUS)

    # Initialize Webcam
    # Create a simple 100x100 colored square as a "camera view"
    cap = cv2.VideoCapture(0)

    velocity = 0    




    while True:
        # breakpoint()
        # Send camera view
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break

        # 1. Resize image (Crucial: InfluxDB has a field size limit)
        # We shrink it so the string isn't too long for the database
        small_frame = cv2.resize(frame, (320, 240))
        
        # 2. Encode to Base64
        _, buffer = cv2.imencode('.jpg', small_frame, [int(cv2.IMWRITE_JPEG_QUALITY), 50])
        jpg_as_text = base64.b64encode(buffer).decode('utf-8')
        # Add the Data URI prefix so Grafana recognizes it as an image
        image_str = f"data:image/jpeg;base64,{jpg_as_text}"


        # send telemetry
        # TODO: ideally velocity is a float not integer so we need to delete column in influx or something and resend as float - also look at other data types
        try:
            point = Point("telemetry") \
                .tag("drone_id", "DD24-B") \
                .field("velocity", velocity) \
                .field("cam_frame", image_str) \
                .time(datetime.utcnow(), WritePrecision.NS)

            write_api.write(bucket, org, point)
            print(f"Sent: Velocity {velocity} + Image Frame")
            
        except Exception as e:
            # print(f"Skipped: Velocity {velocity} - {e}")
            print(e)
        
        # Always increment, regardless of success/failure
        velocity += 1
        
        # time.sleep(1)
        break


    cap.release()

if __name__ == '__main__':
    main()

    # ret, frame = cap.read()
    # print("Ret: ", ret)
    # print("frame: ", frame)
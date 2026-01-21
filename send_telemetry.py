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
from secret import API_TOKEN, ORG, BUCKET, URL


def main():

    # Configuration (Use the details from your InfluxDB setup)
    token = API_TOKEN
    org = ORG
    bucket = BUCKET
    url = URL

    client = InfluxDBClient(url=url, token=token, org=org)
    write_api = client.write_api(write_options=SYNCHRONOUS)

    velocity = 0

    while True:
       
        # send telemetry
        # TODO: ideally velocity is a float not integer so we need to delete column in influx or something and resend as float - also look at other data types
        try:
            point = Point("telemetry") \
                .tag("drone_id", "DD24-B") \
                .field("velocity", velocity) \
                .time(datetime.utcnow(), WritePrecision.NS)

            write_api.write(bucket, org, point)
            print(f"Sent: Velocity {velocity} + Image Frame")
            
        except Exception as e:
            print(f"Skipped: Velocity {velocity} - {e}")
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



import time
import base64
import random
from io import BytesIO
from PIL import Image
from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS
from api_token import API_TOKEN

# Configuration (Use the details from your InfluxDB setup)
token = API_TOKEN
org = "b222f5ecfa84e28f"
bucket = "Senior_Design_Bucket"
url = "https://us-east-1-1.aws.cloud2.influxdata.com"

client = InfluxDBClient(url=url, token=token, org=org)
write_api = client.write_api(write_options=SYNCHRONOUS)

# def get_dummy_image_base64():
#     # Create a simple 100x100 colored square as a "camera view"
#     img = Image.new('RGB', (100, 100), color=(random.randint(0,255), 0, 0))
#     buffered = BytesIO()
#     img.save(buffered, format="JPEG")
#     return base64.b64encode(buffered.getvalue()).decode('utf-8')

velocity = 50

while True:
    
    # image_str = get_dummy_image_base64()

    point = Point("telemetry") \
        .tag("drone_id", "DD24-B") \
        .field("velocity", velocity) \
        # .field("camera_encoded", f"data:image/jpeg;base64,{image_str}")

    write_api.write(bucket, org, point)
    print(f"Sent: Velocity {velocity}")
    # break
    time.sleep(3) # Send every second
    velocity += 1
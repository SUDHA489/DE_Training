from kafka import KafkaProducer
import json, random, time
import uuid
import datetime
producer = KafkaProducer(
    bootstrap_servers='',
    security_protocol='SASL_SSL',
    sasl_mechanism='PLAIN',
    sasl_plain_username='$ConnectionString',
    sasl_plain_password='',
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
    key_serializer=lambda k: str(k).encode('utf-8') if k else None
)


def random_weather_condition():
    return random.choice(["Clear","Rain","Fog","Storm","Cloudy","Snow"])

def generate_weather_event():
    event = {
        "source": "weather",
        "weather_id": str(uuid.uuid4()),
        "flight_id": f"AI{random.randint(100,999)}",
        "weather_day": datetime(2024,random.randint(1, 12),random.randint(1, 28)).strftime("%d/%m/%Y"),
        "weather_hour": random.randint(0,23),
        "temperature_c": random.randint(-10,40),
        "wind_kmph": random.randint(0,100),
        "condition": random_weather_condition()
    }
    return event

while True:
    row = generate_weather_event()
    print("Sending weather update:", row)
    producer.send("airline-eh-dev", key=row["flight_id"], value=row)
    time.sleep(0.05)

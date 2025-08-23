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

def random_airports():
    airports = ["DEL","BOM","BLR","HYD","MAA","CCU","PNQ","AMD","JAI","LKO"]
    origin = random.choice(airports)
    destination = random.choice(airports)
    while destination == origin:
        destination = random.choice(airports)
    return origin, destination

def random_aircraft_type():
    return random.choice(["Airbus A320","Boeing 737","ATR 72","Embraer 190"])

def random_status():
    return random.choice(["ON_TIME","DELAYED","CANCELLED"])

def generate_aircraft_event():
    origin, destination = random_airports()
    event = {
        "source": "aircraft",
        "event_id": str(uuid.uuid4()),
        "flight_id": f"AI{random.randint(100,999)}",
        "aircraft_id": f"AC{random.randint(1000,9999)}",
        "aircraft_type": random_aircraft_type(),
        "origin": origin,
        "destination": destination,
        "flight_day": datetime(2024,random.randint(1, 12),random.randint(1, 28)).strftime("%d/%m/%Y"),
        "hour_of_day": random.randint(0,23),
        "status": random_status(),
        "altitude_ft": random.randint(1000,40000),
        "speed_kmph": random.randint(200,900),
        "temperature_c": random.randint(-50,50),
        "pressure_hpa": random.randint(900,1100)
    }
    return event

while True:
    row = generate_aircraft_event()
    print("Sending aircraft telemetry:", row)
    producer.send("airline-eh-dev", key=row["flight_id"], value=row)
    time.sleep(0.05)

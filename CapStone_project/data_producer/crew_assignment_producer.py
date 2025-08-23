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

def random_shift():
    return random.choice(["Morning","Afternoon","Night"])

def generate_crew_event():
    event = {
        "source": "crew", 
        "assignment_id": str(uuid.uuid4()),
        "flight_id": f"AI{random.randint(100,999)}",
        "crew_id": f"C{random.randint(100,999)}",
        "role": random.choice(["Pilot","Co-Pilot","Cabin Crew"]),
        "assignment_day": datetime(2024,random.randint(1, 12),random.randint(1, 28)).strftime("%d/%m/%Y"),
        "shift": random_shift()
    }
    return event

while True:
    row = generate_crew_event()
    print("Sending crew assignment:", row)
    producer.send("airline-eh-dev", key=row["flight_id"], value=row)
    time.sleep(0.05)

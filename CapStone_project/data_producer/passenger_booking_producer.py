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

def random_payment_method():
    return random.choice(["VISA","MasterCard","AMEX","RUPAY"])

def random_booking_period():
    return random.choice(["Morning","Afternoon","Evening","Night"])

def generate_booking_event():
    event = {
        "source": "passenger",
        "booking_id": str(uuid.uuid4()),
        "flight_id": f"AI{random.randint(100,999)}",
        "passenger_id": f"P{random.randint(1000,9999)}",
        "booking_day": datetime(2024,random.randint(1, 12),random.randint(1, 28)).strftime("%d/%m/%Y"),
        "booking_period": random_booking_period(),
        "seat_number": f"{random.randint(1,50)}{random.choice(['A','B','C','D','E','F'])}",
        "amount": round(random.uniform(5000,50000),2),
        "payment_method": random_payment_method(),
        "passport_number": f"{random.randint(100000000,999999999)}"
    }
    return event

while True:
    row = generate_booking_event()
    print("Sending passenger booking:", row)
    producer.send("airline-eh-dev", key=row["flight_id"], value=row)
    time.sleep(0.05)

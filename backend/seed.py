import random
from datetime import datetime, timedelta
from decimal import Decimal

from sqlalchemy import select, delete

from Mechnic_bookng.backend.app.database import SessionLocal
from Mechnic_bookng.backend.app.models import (
    Booking,
    Customer,
    Mechanic,
    Service,
    Vehicle,
)


random.seed(42)

def clear_data(db):
    db.execute(delete(Booking))
    db.execute(delete(Vehicle))
    db.execute(delete(Customer))
    db.execute(delete(Mechanic))
    db.execute(delete(Service))
    db.commit()


FIRST_NAMES = [
    "Aarav",
    "Arjun",
    "Aditya",
    "Rahul",
    "Rohan",
    "Vikram",
    "Karan",
    "Ankit",
    "Neeraj",
    "Priya",
    "Ananya",
    "Kavya",
    "Sneha",
    "Pooja",
    "Aisha",
]

LAST_NAMES = [
    "Sharma",
    "Verma",
    "Singh",
    "Gupta",
    "Khan",
    "Patel",
    "Mishra",
    "Yadav",
    "Mehta",
    "Agarwal",
]

VEHICLE_MAKES = {
    "Maruti Suzuki": [
        "Swift",
        "Baleno",
        "Brezza",
        "Wagon R",
    ],
    "Hyundai": [
        "i20",
        "Creta",
        "Venue",
        "Verna",
    ],
    "Tata": [
        "Nexon",
        "Punch",
        "Altroz",
        "Harrier",
    ],
    "Honda": [
        "City",
        "Amaze",
        "Elevate",
    ],
    "Mahindra": [
        "Thar",
        "XUV700",
        "Scorpio",
    ],
}


SERVICES = [
    ("Oil Change", "Maintenance", 1200),
    ("Periodic Service", "Maintenance", 2500),
    ("Battery Replacement", "Battery", 4500),
    ("Brake Repair", "Repair", 3000),
    ("Tyre Replacement", "Tyres", 5500),
    ("Wheel Alignment", "Tyres", 1000),
    ("AC Service", "AC Service", 2200),
    ("Engine Diagnostics", "Engine", 1800),
    ("Engine Repair", "Engine", 7500),
    ("Vehicle Inspection", "Inspection", 800),
]


MECHANIC_STATUSES = [
    "AVAILABLE",
    "BUSY",
    "OFFLINE",
    "ON_LEAVE",
]


BOOKING_STATUSES = [
    "PENDING",
    "ASSIGNED",
    "MECHANIC_ON_THE_WAY",
    "IN_PROGRESS",
    "COMPLETED",
    "CANCELLED",
]


def random_name():
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"


def create_customers(db, count=60):
    customers = []

    for i in range(count):
        name = random_name()

        customer = Customer(
            name=name,
            phone=f"+91{random.randint(7000000000, 9999999999)}",
            email=f"customer{i + 1}@example.com",
        )

        customers.append(customer)

    db.add_all(customers)
    db.flush()

    return customers


def create_vehicles(db, customers):
    vehicles = []

    registration_numbers = set()

    for customer in customers:
        vehicle_count = random.randint(1, 2)

        for _ in range(vehicle_count):
            while True:
                registration = (
                    f"UP32"
                    f"{random.choice('ABCDEFGH')}"
                    f"{random.randint(1000, 9999)}"
                )

                if registration not in registration_numbers:
                    registration_numbers.add(registration)
                    break

            make = random.choice(list(VEHICLE_MAKES.keys()))
            model = random.choice(VEHICLE_MAKES[make])

            vehicle = Vehicle(
                customer_id=customer.id,
                registration_number=registration,
                make=make,
                model=model,
                year=random.randint(2016, 2026),
            )

            vehicles.append(vehicle)

    db.add_all(vehicles)
    db.flush()

    return vehicles


def create_mechanics(db, count=25):
    mechanics = []

    for _ in range(count):
        mechanic = Mechanic(
            name=f"Mechanic {random_name()}",
            phone=f"+91{random.randint(7000000000, 9999999999)}",
            status=random.choice(MECHANIC_STATUSES),
            jobs_completed=random.randint(10, 300),
        )

        mechanics.append(mechanic)

    db.add_all(mechanics)
    db.flush()

    return mechanics


def create_services(db):
    existing = db.execute(
        select(Service)
    ).scalars().all()

    if existing:
        return existing

    services = []

    for name, category, price in SERVICES:
        service = Service(
            name=name,
            category=category,
            base_price=Decimal(str(price)),
        )

        services.append(service)

    db.add_all(services)
    db.flush()

    return services


def create_bookings(
    db,
    customers,
    vehicles,
    mechanics,
    services,
    count=750,
):
    bookings = []

    vehicle_by_customer = {}

    for vehicle in vehicles:
        vehicle_by_customer.setdefault(
            vehicle.customer_id,
            [],
        ).append(vehicle)

    now = datetime.utcnow()

    for _ in range(count):
        customer = random.choice(customers)

        vehicle = random.choice(
            vehicle_by_customer[customer.id]
        )

        service = random.choice(services)

        status = random.choices(
            BOOKING_STATUSES,
            weights=[
                15,
                15,
                10,
                10,
                40,
                10,
            ],
        )[0]

        mechanic = None

        if status != "PENDING":
            mechanic = random.choice(mechanics)

        scheduled_at = now + timedelta(
            days=random.randint(-60, 30),
            hours=random.randint(0, 23),
            minutes=random.choice([0, 15, 30, 45]),
        )

        amount = Decimal(
            str(
                max(
                    500,
                    float(service.base_price)
                    + random.randint(-300, 2500),
                )
            )
        ).quantize(Decimal("0.01"))

        booking = Booking(
            customer_id=customer.id,
            vehicle_id=vehicle.id,
            mechanic_id=mechanic.id if mechanic else None,
            service_id=service.id,
            status=status,
            amount=amount,
            scheduled_at=scheduled_at,
        )

        bookings.append(booking)

    db.add_all(bookings)
    db.flush()

    return bookings


def seed():
    db = SessionLocal()

    try:
        print("Clearing existing data...")
        clear_data(db)

        print("Creating customers...")
        customers = create_customers(db)
        
        print("Creating customers...")
        customers = create_customers(db)

        print("Creating vehicles...")
        vehicles = create_vehicles(db, customers)

        print("Creating mechanics...")
        mechanics = create_mechanics(db)

        print("Creating services...")
        services = create_services(db)

        print("Creating bookings...")
        bookings = create_bookings(
            db,
            customers,
            vehicles,
            mechanics,
            services,
        )

        db.commit()

        print()
        print("Seed completed successfully!")
        print(f"Customers: {len(customers)}")
        print(f"Vehicles: {len(vehicles)}")
        print(f"Mechanics: {len(mechanics)}")
        print(f"Services: {len(services)}")
        print(f"Bookings: {len(bookings)}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed()
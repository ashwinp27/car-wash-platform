from decimal import Decimal
from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.database import SessionLocal
from app.models import Business, Branch, Service


with SessionLocal() as db:
    try:
        business = Business(
            name="Demo Car Wash",
            slug=f"demo-{uuid4().hex}"
        )

        db.add(business)
        db.flush()

        print("PASS: Business created")

        branch = Branch(
            business_id=business.id,
            name="Main Branch"
        )

        db.add(branch)
        db.flush()

        print("PASS: Branch created")
        print("Booking mode:", branch.booking_mode)

        services = [
            Service(
                business_id=business.id,
                name="Top Wash",
                price=Decimal("300.00"),
                duration_minutes=20
            ),
            Service(
                business_id=business.id,
                name="Full Wash",
                price=Decimal("500.00"),
                duration_minutes=40
            )
        ]

        db.add_all(services)
        db.flush()

        print("PASS: Services created")

        records = db.scalars(
            select(Service).where(
                Service.business_id == business.id
            )
        ).all()

        assert len(records) == 2

        print("\nServices:")

        for service in records:
            print(
                service.name,
                service.price,
                service.duration_minutes
            )

        try:
            with db.begin_nested():
                invalid_service = Service(
                    business_id=business.id,
                    name="Invalid Service",
                    price=Decimal("-100.00"),
                    duration_minutes=20
                )

                db.add(invalid_service)
                db.flush()

        except IntegrityError:
            print("PASS: Negative price rejected")

        else:
            raise AssertionError(
                "Negative price was incorrectly accepted"
            )

        print("\nAll database smoke tests passed.")

    finally:
        db.rollback()
        print("Temporary test records rolled back.")

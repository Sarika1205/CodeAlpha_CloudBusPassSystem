from app import app
from models import db, User, Route, PassType
from werkzeug.security import generate_password_hash

with app.app_context():
    db.create_all()

    # Admin
    admin = User.query.filter_by(email="admin@bus.com").first()
    if not admin:
        admin = User(
            name="Admin",
            email="admin@bus.com",
            password_hash=generate_password_hash("admin123"),
            role="admin"
        )
        db.session.add(admin)

    # Sample routes
    if Route.query.count() == 0:
        routes = [
            Route(source="Chennai", destination="Coimbatore", base_fare=120),
            Route(source="Chennai", destination="Madurai", base_fare=150),
            Route(source="Trichy", destination="Salem", base_fare=90),
            Route(source="Erode", destination="Coimbatore", base_fare=70),
        ]
        db.session.add_all(routes)

    # Sample pass types
    if PassType.query.count() == 0:
        pass_types = [
            PassType(name="Daily Pass", duration_days=1, multiplier=1.0),
            PassType(name="Weekly Pass", duration_days=7, multiplier=5.5),
            PassType(name="Monthly Pass", duration_days=30, multiplier=20.0),
        ]
        db.session.add_all(pass_types)

    db.session.commit()
    print("Database initialized successfully!")
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default="user")  # user / admin

    passes = db.relationship("BusPass", backref="user", lazy=True)


class Route(db.Model):
    __tablename__ = "routes"

    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(100), nullable=False)
    destination = db.Column(db.String(100), nullable=False)
    base_fare = db.Column(db.Float, nullable=False)

    passes = db.relationship("BusPass", backref="route", lazy=True)


class PassType(db.Model):
    __tablename__ = "pass_types"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    duration_days = db.Column(db.Integer, nullable=False)
    multiplier = db.Column(db.Float, nullable=False)

    passes = db.relationship("BusPass", backref="pass_type", lazy=True)


class BusPass(db.Model):
    __tablename__ = "bus_passes"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    route_id = db.Column(db.Integer, db.ForeignKey("routes.id"), nullable=False)
    pass_type_id = db.Column(db.Integer, db.ForeignKey("pass_types.id"), nullable=False)
    fare = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default="Pending")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
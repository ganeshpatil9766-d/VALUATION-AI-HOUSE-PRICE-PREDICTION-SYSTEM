from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False, index=True)
    phone = db.Column(db.String(20))
    city = db.Column(db.String(80))
    password_hash = db.Column(db.String(255), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    predictions = db.relationship("PredictionHistory", backref="user", lazy=True,
                                   cascade="all, delete-orphan")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class PredictionHistory(db.Model):
    __tablename__ = "prediction_history"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    city = db.Column(db.String(80))
    locality = db.Column(db.String(120))
    property_type = db.Column(db.String(40))
    bhk = db.Column(db.Integer)
    carpet_area_sqft = db.Column(db.Float)
    builtup_area_sqft = db.Column(db.Float)
    bathrooms = db.Column(db.Integer)
    parking = db.Column(db.Integer)
    floor = db.Column(db.Integer)
    total_floors = db.Column(db.Integer)
    property_age_years = db.Column(db.Integer)
    furnishing = db.Column(db.String(40))
    amenities = db.Column(db.Text)
    nearby_facilities = db.Column(db.Text)

    estimated_price = db.Column(db.Float)
    price_per_sqft = db.Column(db.Float)
    price_range_low = db.Column(db.Float)
    price_range_high = db.Column(db.Float)
    confidence_score = db.Column(db.Integer)
    model_used = db.Column(db.String(60))
    forecast_1y = db.Column(db.Float)
    forecast_3y = db.Column(db.Float)
    forecast_5y = db.Column(db.Float)
    market_trend_direction = db.Column(db.String(20))
    investment_verdict = db.Column(db.String(40))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class ContactMessage(db.Model):
    __tablename__ = "contact_messages"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(150), nullable=False)
    subject = db.Column(db.String(200))
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    resolved = db.Column(db.Boolean, default=False)

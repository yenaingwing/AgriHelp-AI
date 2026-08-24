from datetime import datetime

from app import db


class Crop(db.Model):
    __tablename__ = "crops"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False,
        index=True
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    problems = db.relationship(
        "CropProblem",
        back_populates="crop",
        cascade="all, delete-orphan"
    )

    diagnoses = db.relationship(
        "Diagnosis",
        back_populates="crop"
    )

    def __repr__(self):
        return f"<Crop {self.name}>"


class CropProblem(db.Model):
    __tablename__ = "crop_problems"

    id = db.Column(db.Integer, primary_key=True)

    crop_id = db.Column(
        db.Integer,
        db.ForeignKey("crops.id"),
        nullable=False,
        index=True
    )

    name = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    crop = db.relationship(
        "Crop",
        back_populates="problems"
    )

    diagnoses = db.relationship(
        "Diagnosis",
        back_populates="crop_problem"
    )

    def __repr__(self):
        return f"<CropProblem {self.name}>"
    
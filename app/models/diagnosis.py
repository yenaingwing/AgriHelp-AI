from datetime import datetime

from app import db


class Diagnosis(db.Model):
    __tablename__ = "diagnoses"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    crop_id = db.Column(
        db.Integer,
        db.ForeignKey("crops.id"),
        nullable=False,
        index=True
    )

    problem_id = db.Column(
        db.Integer,
        db.ForeignKey("crop_problems.id"),
        nullable=True,
        index=True
    )

    additional_information = db.Column(
        db.Text,
        nullable=True
    )

    ai_response = db.Column(
        db.Text,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    user = db.relationship(
        "User",
        back_populates="diagnoses"
    )

    crop = db.relationship(
        "Crop",
        back_populates="diagnoses"
    )

    crop_problem = db.relationship(
        "CropProblem",
        back_populates="diagnoses"
    )

    def __repr__(self):
        return f"<Diagnosis {self.id}>"
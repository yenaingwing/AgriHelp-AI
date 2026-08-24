from app import create_app, db
from app.models.crop import Crop, CropProblem

app = create_app()

def seed_data():
    with app.app_context():
        # Prevent duplicate seeding
        if Crop.query.first():
            print("Database already contains crop data.")
            return

        crops_data = [
            {
                "name": "Rice",
                "description": "Staple cereal grain grown in wet conditions.",
                "problems": [
                    ("Rice Blast", "Fungal infection causing leaf lesions and neck rot."),
                    ("Brown Spot", "Fungal disease leading to oval spots on leaves."),
                    ("Bacterial Leaf Blight", "Bacterial attack causing wilting and leaf desiccation.")
                ]
            },
            {
                "name": "Tomato",
                "description": "Popular vegetable crop susceptible to foliar diseases.",
                "problems": [
                    ("Tomato Leaf Curl Virus", "Transmitted by whiteflies, leading to stunted growth and curled leaves."),
                    ("Early Blight", "Fungal leaf spot causing dark concentric rings."),
                    ("Late Blight", "Water-soaked lesions on leaves and fruit, spreading rapidly in wet conditions.")
                ]
            },
            {
                "name": "Corn (Maize)",
                "description": "Essential cereal grain used for food and livestock feed.",
                "problems": [
                    ("Corn Smut", "Fungal growth causing galls on ears and leaves."),
                    ("Northern Leaf Blight", "Long elliptical greyish lesions on leaves."),
                    ("Fall Armyworm", "Insect pest eating central whorl leaves.")
                ]
            }
        ]

        for c_data in crops_data:
            crop = Crop(name=c_data["name"], description=c_data["description"])
            db.session.add(crop)
            db.session.flush()  # Gets crop.id

            for p_name, p_desc in c_data["problems"]:
                problem = CropProblem(crop_id=crop.id, name=p_name, description=p_desc)
                db.session.add(problem)

        db.session.commit()
        print("Database successfully seeded with initial crops and problems!")

if __name__ == "__main__":
    seed_data()
    
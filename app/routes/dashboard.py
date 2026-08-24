from flask import Blueprint, render_template, request, jsonify, session
from app.models import Crop, CropProblem, Diagnosis
from app.services.ai_service import generate_agricultural_advice
from app import db, login_required

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
@login_required
def index():
    user_id = session.get('user_id')
    recent_diagnoses = Diagnosis.query.filter_by(user_id=user_id).order_by(Diagnosis.created_at.desc()).limit(5).all()
    return render_template('dashboard.html', history=recent_diagnoses)

@dashboard_bp.route('/api/diagnose', methods=['POST'])
@login_required
def diagnose():
    data = request.get_json()
    crop_name = data.get('crop_name', '').strip()
    problem_name = data.get('problem_name', '').strip()
    additional_info = data.get('additional_info', '').strip()

    if not crop_name or not problem_name:
        return jsonify({"status": "error", "message": "Please enter both crop name and problem."}), 400

    try:
        # Get existing crop or create new record dynamically
        crop = Crop.query.filter(Crop.name.ilike(crop_name)).first()
        if not crop:
            crop = Crop(name=crop_name.title())
            db.session.add(crop)
            db.session.flush()

        # Get existing problem or create new record dynamically
        problem = CropProblem.query.filter_by(crop_id=crop.id).filter(CropProblem.name.ilike(problem_name)).first()
        if not problem:
            problem = CropProblem(crop_id=crop.id, name=problem_name.title())
            db.session.add(problem)
            db.session.flush()

        # Generate advice using Gemini API
        ai_advice = generate_agricultural_advice(crop.name, problem.name, additional_info)

        # Save diagnosis history
        diagnosis = Diagnosis(
            user_id=session.get('user_id'),
            crop_id=crop.id,
            problem_id=problem.id,
            additional_information=additional_info,
            ai_response=ai_advice
        )
        db.session.add(diagnosis)
        db.session.commit()

        return jsonify({
            "status": "success",
            "advice": ai_advice,
            "crop": crop.name,
            "problem": problem.name
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": f"Server error: {str(e)}"}), 500
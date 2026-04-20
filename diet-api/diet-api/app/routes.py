from datetime import datetime
from flask import Blueprint, jsonify, request
from .database import db
from .models import Meal

meals_bp = Blueprint("meals", __name__, url_prefix="/meals")


def parse_datetime(dt_str):
    """Parse ISO 8601 datetime string."""
    for fmt in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(dt_str, fmt)
        except ValueError:
            continue
    raise ValueError(f"Invalid datetime format: {dt_str}")


# ── CREATE ────────────────────────────────────────────────────────────────────
@meals_bp.route("", methods=["POST"])
def create_meal():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    name = data.get("name", "").strip()
    if not name:
        return jsonify({"error": "Field 'name' is required"}), 400

    if "on_diet" not in data:
        return jsonify({"error": "Field 'on_diet' is required"}), 400

    meal_datetime = datetime.utcnow()
    if "meal_datetime" in data:
        try:
            meal_datetime = parse_datetime(data["meal_datetime"])
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    meal = Meal(
        name=name,
        description=data.get("description"),
        meal_datetime=meal_datetime,
        on_diet=bool(data["on_diet"]),
    )
    db.session.add(meal)
    db.session.commit()

    return jsonify({"message": "Meal created successfully", "meal": meal.to_dict()}), 201


# ── READ ALL ──────────────────────────────────────────────────────────────────
@meals_bp.route("", methods=["GET"])
def list_meals():
    meals = Meal.query.order_by(Meal.meal_datetime.desc()).all()
    return jsonify({"meals": [m.to_dict() for m in meals], "total": len(meals)}), 200


# ── READ ONE ──────────────────────────────────────────────────────────────────
@meals_bp.route("/<int:meal_id>", methods=["GET"])
def get_meal(meal_id):
    meal = db.session.get(Meal, meal_id)
    if not meal:
        return jsonify({"error": "Meal not found"}), 404
    return jsonify({"meal": meal.to_dict()}), 200


# ── UPDATE ────────────────────────────────────────────────────────────────────
@meals_bp.route("/<int:meal_id>", methods=["PUT"])
def update_meal(meal_id):
    meal = db.session.get(Meal, meal_id)
    if not meal:
        return jsonify({"error": "Meal not found"}), 404

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    if "name" in data:
        name = data["name"].strip()
        if not name:
            return jsonify({"error": "Field 'name' cannot be empty"}), 400
        meal.name = name

    if "description" in data:
        meal.description = data["description"]

    if "meal_datetime" in data:
        try:
            meal.meal_datetime = parse_datetime(data["meal_datetime"])
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    if "on_diet" in data:
        meal.on_diet = bool(data["on_diet"])

    meal.updated_at = datetime.utcnow()
    db.session.commit()

    return jsonify({"message": "Meal updated successfully", "meal": meal.to_dict()}), 200


# ── DELETE ────────────────────────────────────────────────────────────────────
@meals_bp.route("/<int:meal_id>", methods=["DELETE"])
def delete_meal(meal_id):
    meal = db.session.get(Meal, meal_id)
    if not meal:
        return jsonify({"error": "Meal not found"}), 404

    db.session.delete(meal)
    db.session.commit()

    return jsonify({"message": "Meal deleted successfully"}), 200


# ── METRICS ───────────────────────────────────────────────────────────────────
@meals_bp.route("/metrics", methods=["GET"])
def get_metrics():
    meals = Meal.query.order_by(Meal.meal_datetime.asc()).all()
    total = len(meals)
    on_diet = sum(1 for m in meals if m.on_diet)
    off_diet = total - on_diet

    best_streak = 0
    current_streak = 0
    for meal in meals:
        if meal.on_diet:
            current_streak += 1
            best_streak = max(best_streak, current_streak)
        else:
            current_streak = 0

    return jsonify({
        "total_meals": total,
        "on_diet": on_diet,
        "off_diet": off_diet,
        "diet_percentage": round((on_diet / total * 100), 2) if total else 0,
        "best_on_diet_streak": best_streak,
    }), 200

from datetime import datetime, timezone

from bson import ObjectId
from flask import Blueprint, jsonify, request

from app.extensions import mongo

medicines_bp = Blueprint("medicines", __name__)


@medicines_bp.route("/api/medicines", methods=["POST"])
def add_medicine():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Request body must contain valid JSON."
        }), 400

    required_fields = [
        "medicine_code",
        "name",
        "strength",
        "dosage_form",
        "unit",
        "reorder_level"
    ]

    for field in required_fields:
        if field not in data or data[field] is None or data[field] == "":
            return jsonify({
                "status": "error",
                "message": f"{field} is required."
            }), 400

    for field in required_fields[:-1]:
        if not isinstance(data[field], str) or not data[field].strip():
            return jsonify({
                "status": "error",
                "message": f"{field} must be a non-empty string."
            }), 400

    reorder_level = data["reorder_level"]

    if (
        isinstance(reorder_level, bool)
        or not isinstance(reorder_level, (int, float))
        or reorder_level < 0
    ):
        return jsonify({
            "status": "error",
            "message": "Reorder level must be a non-negative number."
        }), 400

    medicine_code = data["medicine_code"].strip().upper()

    existing_medicine = mongo.db.medicines.find_one({
        "medicine_code": medicine_code
    })

    if existing_medicine:
        return jsonify({
            "status": "error",
            "message": "A medicine with this code already exists."
        }), 409

    now = datetime.now(timezone.utc)

    medicine = {
        "medicine_code": medicine_code,
        "name": data["name"].strip(),
        "strength": data["strength"].strip(),
        "dosage_form": data["dosage_form"].strip(),
        "unit": data["unit"].strip(),
        "reorder_level": reorder_level,
        "is_active": True,
        "created_at": now,
        "updated_at": now
    }

    result = mongo.db.medicines.insert_one(medicine)

    return jsonify({
        "status": "success",
        "message": "Medicine added successfully.",
        "medicine_id": str(result.inserted_id)
    }), 201

@medicines_bp.route("/api/medicines", methods=["GET"])
def get_medicines():
    medicines = list(mongo.db.medicines.find())

    for medicine in medicines:
        medicine["_id"] = str(medicine["_id"])

        if "created_at" in medicine:
            medicine["created_at"] = medicine["created_at"].isoformat()

        if "updated_at" in medicine:
            medicine["updated_at"] = medicine["updated_at"].isoformat()

    return jsonify({
        "status": "success",
        "count": len(medicines),
        "medicines": medicines
    }), 200

@medicines_bp.route("/api/medicines/<medicine_id>", methods=["GET"])
def get_medicine(medicine_id):

    if not ObjectId.is_valid(medicine_id):
        return jsonify({
            "status": "error",
            "message": "Invalid medicine ID."
        }), 400

    medicine = mongo.db.medicines.find_one({
        "_id": ObjectId(medicine_id)
    })

    if not medicine:
        return jsonify({
            "status": "error",
            "message": "Medicine not found."
        }), 404

    medicine["_id"] = str(medicine["_id"])
    medicine["created_at"] = medicine["created_at"].isoformat()
    medicine["updated_at"] = medicine["updated_at"].isoformat()

    return jsonify({
        "status": "success",
        "medicine": medicine
    }), 200

@medicines_bp.route("/api/medicines/<medicine_id>", methods=["PUT"])
def update_medicine(medicine_id):

    if not ObjectId.is_valid(medicine_id):
        return jsonify({
            "status": "error",
            "message": "Invalid medicine ID."
        }), 400

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({
            "status": "error",
            "message": "Provide valid JSON data to update."
        }), 400

    allowed_fields = [
        "name",
        "strength",
        "dosage_form",
        "unit",
        "reorder_level"
    ]

    updates = {}

    for field in allowed_fields:
        if field in data:
            value = data[field]

            if field == "reorder_level":
                if (
                    isinstance(value, bool)
                    or not isinstance(value, (int, float))
                    or value < 0
                ):
                    return jsonify({
                        "status": "error",
                        "message": "Reorder level must be a non-negative number."
                    }), 400
            elif not isinstance(value, str) or not value.strip():
                return jsonify({
                    "status": "error",
                    "message": f"{field} must be a non-empty string."
                }), 400

            updates[field] = value if field == "reorder_level" else value.strip()

    if not updates:
        return jsonify({
            "status": "error",
            "message": "No valid fields provided for update."
        }), 400

    updates["updated_at"] = datetime.now(timezone.utc)

    result = mongo.db.medicines.update_one(
        {"_id": ObjectId(medicine_id)},
        {"$set": updates}
    )

    if result.matched_count == 0:
        return jsonify({
            "status": "error",
            "message": "Medicine not found."
        }), 404

    return jsonify({
        "status": "success",
        "message": "Medicine updated successfully."
    }), 200

@medicines_bp.route("/api/medicines/<medicine_id>/status", methods=["PATCH"])
def update_medicine_status(medicine_id):

    if not ObjectId.is_valid(medicine_id):
        return jsonify({
            "status": "error",
            "message": "Invalid medicine ID."
        }), 400

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not isinstance(data.get("is_active"), bool):
        return jsonify({
            "status": "error",
            "message": "is_active must be true or false."
        }), 400

    result = mongo.db.medicines.update_one(
        {"_id": ObjectId(medicine_id)},
        {
            "$set": {
                "is_active": data["is_active"],
                "updated_at": datetime.now(timezone.utc)
            }
        }
    )

    if result.matched_count == 0:
        return jsonify({
            "status": "error",
            "message": "Medicine not found."
        }), 404

    return jsonify({
        "status": "success",
        "message": "Medicine status updated successfully.",
        "is_active": data["is_active"]
    }), 200
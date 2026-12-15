from bson import ObjectId

from datetime import datetime, timezone

from flask import Blueprint, jsonify, request

from app.extensions import mongo

suppliers_bp = Blueprint("suppliers", __name__)


@suppliers_bp.route("/api/suppliers", methods=["POST"])
def add_supplier():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Request body must contain valid JSON."
        }), 400

    required_fields = [
        "supplier_code",
        "name",
        "contact_person",
        "phone",
        "email",
        "address"
    ]

    for field in required_fields:
        if field not in data or not isinstance(data[field], str) or not data[field].strip():
            return jsonify({
                "status": "error",
                "message": f"{field} is required and must be a non-empty string."
            }), 400

    supplier_code = data["supplier_code"].strip().upper()

    existing_supplier = mongo.db.suppliers.find_one({
        "supplier_code": supplier_code
    })

    if existing_supplier:
        return jsonify({
            "status": "error",
            "message": "A supplier with this code already exists."
        }), 409

    now = datetime.now(timezone.utc)

    supplier = {
        "supplier_code": supplier_code,
        "name": data["name"].strip(),
        "contact_person": data["contact_person"].strip(),
        "phone": data["phone"].strip(),
        "email": data["email"].strip(),
        "address": data["address"].strip(),
        "is_active": True,
        "created_at": now,
        "updated_at": now
    }

    result = mongo.db.suppliers.insert_one(supplier)

    return jsonify({
        "status": "success",
        "message": "Supplier added successfully.",
        "supplier_id": str(result.inserted_id)
    }), 201

@suppliers_bp.route("/api/suppliers", methods=["GET"])
def get_suppliers():

    suppliers = list(mongo.db.suppliers.find())

    for supplier in suppliers:
        supplier["_id"] = str(supplier["_id"])

        if "created_at" in supplier:
            supplier["created_at"] = supplier["created_at"].isoformat()

        if "updated_at" in supplier:
            supplier["updated_at"] = supplier["updated_at"].isoformat()

    return jsonify({
        "status": "success",
        "count": len(suppliers),
        "suppliers": suppliers
    }), 200

@suppliers_bp.route("/api/suppliers/<supplier_id>", methods=["GET"])
def get_supplier(supplier_id):

    if not ObjectId.is_valid(supplier_id):
        return jsonify({
            "status": "error",
            "message": "Invalid supplier ID."
        }), 400

    supplier = mongo.db.suppliers.find_one({
        "_id": ObjectId(supplier_id)
    })

    if not supplier:
        return jsonify({
            "status": "error",
            "message": "Supplier not found."
        }), 404

    supplier["_id"] = str(supplier["_id"])

    if "created_at" in supplier:
        supplier["created_at"] = supplier["created_at"].isoformat()

    if "updated_at" in supplier:
        supplier["updated_at"] = supplier["updated_at"].isoformat()

    return jsonify({
        "status": "success",
        "supplier": supplier
    }), 200

@suppliers_bp.route("/api/suppliers/<supplier_id>", methods=["PUT"])
def update_supplier(supplier_id):

    if not ObjectId.is_valid(supplier_id):
        return jsonify({
            "status": "error",
            "message": "Invalid supplier ID."
        }), 400

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({
            "status": "error",
            "message": "Provide valid JSON data to update."
        }), 400

    allowed_fields = [
        "name",
        "contact_person",
        "phone",
        "email",
        "address"
    ]

    updates = {}

    for field in allowed_fields:
        if field in data:
            value = data[field]

            if not isinstance(value, str) or not value.strip():
                return jsonify({
                    "status": "error",
                    "message": f"{field} must be a non-empty string."
                }), 400

            updates[field] = value.strip()

    if not updates:
        return jsonify({
            "status": "error",
            "message": "No valid fields provided for update."
        }), 400

    updates["updated_at"] = datetime.now(timezone.utc)

    result = mongo.db.suppliers.update_one(
        {"_id": ObjectId(supplier_id)},
        {"$set": updates}
    )

    if result.matched_count == 0:
        return jsonify({
            "status": "error",
            "message": "Supplier not found."
        }), 404

    return jsonify({
        "status": "success",
        "message": "Supplier updated successfully."
    }), 200

@suppliers_bp.route("/api/suppliers/<supplier_id>/status", methods=["PATCH"])
def update_supplier_status(supplier_id):

    if not ObjectId.is_valid(supplier_id):
        return jsonify({
            "status": "error",
            "message": "Invalid supplier ID."
        }), 400

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not isinstance(data.get("is_active"), bool):
        return jsonify({
            "status": "error",
            "message": "is_active must be true or false."
        }), 400

    result = mongo.db.suppliers.update_one(
        {"_id": ObjectId(supplier_id)},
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
            "message": "Supplier not found."
        }), 404

    return jsonify({
        "status": "success",
        "message": "Supplier status updated successfully.",
        "is_active": data["is_active"]
    }), 200
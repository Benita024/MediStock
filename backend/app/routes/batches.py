import logging
import math

from datetime import datetime, timezone, date

from bson import ObjectId
from pymongo.errors import DuplicateKeyError
from flask import Blueprint, jsonify, request

from app.extensions import mongo

batches_bp = Blueprint("batches", __name__)

logger = logging.getLogger(__name__)

@batches_bp.route("/api/batches", methods=["POST"])
def add_batch():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Request body must contain valid JSON."
        }), 400

    required_fields = [
        "medicine_id",
        "supplier_id",
        "batch_number",
        "manufactured_on",
        "expires_on",
        "received_on",
        "received_quantity",
        "unit_cost"
    ]

    for field in required_fields:
        if field not in data or data[field] is None or data[field] == "":
            return jsonify({
                "status": "error",
                "message": f"{field} is required."
            }), 400

    # Validate medicine ID
    if not isinstance(data["medicine_id"], str) or not ObjectId.is_valid(data["medicine_id"]):
        return jsonify({
            "status": "error",
            "message": "Invalid medicine ID."
        }), 400

    # Validate supplier ID
    if not isinstance(data["supplier_id"], str) or not ObjectId.is_valid(data["supplier_id"]):
        return jsonify({
            "status": "error",
            "message": "Invalid supplier ID."
        }), 400

    medicine_id = ObjectId(data["medicine_id"])
    supplier_id = ObjectId(data["supplier_id"])

    # Check whether medicine exists and is active
    medicine = mongo.db.medicines.find_one({
        "_id": medicine_id,
        "is_active": True
    })

    if not medicine:
        return jsonify({
            "status": "error",
            "message": "Medicine not found or inactive."
        }), 404

    # Check whether supplier exists and is active
    supplier = mongo.db.suppliers.find_one({
        "_id": supplier_id,
        "is_active": True
    })

    if not supplier:
        return jsonify({
            "status": "error",
            "message": "Supplier not found or inactive."
        }), 404

    # Validate batch number
    if not isinstance(data["batch_number"], str) or not data["batch_number"].strip():
        return jsonify({
            "status": "error",
            "message": "Batch number must be a non-empty string."
        }), 400

    batch_number = data["batch_number"].strip().upper()

    # Prevent duplicate batch numbers for the same medicine
    existing_batch = mongo.db.batches.find_one({
        "medicine_id": medicine_id,
        "batch_number": batch_number
    })

    if existing_batch:
        return jsonify({
            "status": "error",
            "message": "This batch number already exists for this medicine."
        }), 409

    # Validate date input types
    date_fields = [
        "manufactured_on",
        "expires_on",
        "received_on"
    ]

    if not all(isinstance(data[field], str) for field in date_fields):
        return jsonify({
            "status": "error",
            "message": "Dates must be strings in YYYY-MM-DD format."
        }), 400

    # Parse dates
    try:
        manufactured_on = date.fromisoformat(data["manufactured_on"])
        expires_on = date.fromisoformat(data["expires_on"])
        received_on = date.fromisoformat(data["received_on"])
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Dates must use YYYY-MM-DD format."
        }), 400

    # Validate date relationships
    if manufactured_on > received_on:
        return jsonify({
            "status": "error",
            "message": "Manufacturing date cannot be after received date."
        }), 400

    if expires_on <= manufactured_on:
        return jsonify({
            "status": "error",
            "message": "Expiry date must be after manufacturing date."
        }), 400

    if expires_on <= received_on:
        return jsonify({
            "status": "error",
            "message": "Cannot receive a batch that is already expired."
        }), 400

    if received_on > date.today():
        return jsonify({
            "status": "error",
            "message": "Received date cannot be in the future."
        }), 400

    # Validate received quantity
    quantity = data["received_quantity"]

    if (
        isinstance(quantity, bool)
        or not isinstance(quantity, int)
        or quantity <= 0
    ):
        return jsonify({
            "status": "error",
            "message": "Received quantity must be a positive integer."
        }), 400

    # Validate unit cost
    unit_cost = data["unit_cost"]

    if (
        isinstance(unit_cost, bool)
        or not isinstance(unit_cost, (int, float))
        or not math.isfinite(unit_cost)
        or unit_cost < 0
    ):
        return jsonify({
            "status": "error",
            "message": "Unit cost must be a finite, non-negative number."
        }), 400

    # Prepare batch document
    now = datetime.now(timezone.utc)

    batch = {
        "medicine_id": medicine_id,
        "supplier_id": supplier_id,
        "batch_number": batch_number,
        "manufactured_on": datetime.combine(
            manufactured_on, datetime.min.time(), tzinfo=timezone.utc
        ),
        "expires_on": datetime.combine(
            expires_on, datetime.min.time(), tzinfo=timezone.utc
        ),
        "received_on": datetime.combine(
            received_on, datetime.min.time(), tzinfo=timezone.utc
        ),
        "received_quantity": quantity,
        "available_quantity": quantity,
        "unit_cost": unit_cost,
        "status": "active",
        "created_at": now,
        "updated_at": now
    }


    # Create batch and initial stock transaction atomically

    # Create batch and initial stock transaction atomically
    try:
        with mongo.cx.start_session() as session:
            with session.start_transaction():

                result = mongo.db.batches.insert_one(
                    batch,
                    session=session
                )

                stock_transaction = {
                    "medicine_id": medicine_id,
                    "batch_id": result.inserted_id,
                    "transaction_type": "INITIAL_RECEIPT",
                    "quantity": quantity,
                    "quantity_delta": quantity,
                    "quantity_before": 0,
                    "quantity_after": quantity,
                    "occurred_at": now,
                    "reason": "Initial batch receipt"
                }

                mongo.db.stock_transactions.insert_one(
                    stock_transaction,
                    session=session
                )

    except DuplicateKeyError:
        return jsonify({
            "status": "error",
            "message": "This batch number already exists for this medicine."
        }), 409

    except Exception:
        logger.exception("Batch creation transaction failed.")
        return jsonify({
            "status": "error",
            "message": "Batch creation failed. No inventory changes were saved."
        }), 500


    return jsonify({
        "status": "success",
        "message": "Batch and initial stock transaction created successfully.",
        "batch_id": str(result.inserted_id)
    }), 201



@batches_bp.route("/api/batches", methods=["GET"])
def get_batches():

    batches = list(mongo.db.batches.find())

    for batch in batches:
        batch["_id"] = str(batch["_id"])
        batch["medicine_id"] = str(batch["medicine_id"])
        batch["supplier_id"] = str(batch["supplier_id"])

        # Convert dates and timestamps to ISO strings
        for field in [
            "manufactured_on",
            "expires_on",
            "received_on",
            "created_at",
            "updated_at"
        ]:
            if field in batch and batch[field]:
                batch[field] = batch[field].isoformat()

    return jsonify({
        "status": "success",
        "count": len(batches),
        "batches": batches
    }), 200



@batches_bp.route("/api/batches/<batch_id>", methods=["GET"])
def get_batch(batch_id):

    # Validate batch ID
    if not ObjectId.is_valid(batch_id):
        return jsonify({
            "status": "error",
            "message": "Invalid batch ID."
        }), 400

    batch = mongo.db.batches.find_one({
        "_id": ObjectId(batch_id)
    })

    if not batch:
        return jsonify({
            "status": "error",
            "message": "Batch not found."
        }), 404

    # Convert ObjectIds to strings
    batch["_id"] = str(batch["_id"])
    batch["medicine_id"] = str(batch["medicine_id"])
    batch["supplier_id"] = str(batch["supplier_id"])

    # Convert dates and timestamps to ISO strings
    for field in [
        "manufactured_on",
        "expires_on",
        "received_on",
        "created_at",
        "updated_at"
    ]:
        if field in batch and batch[field]:
            batch[field] = batch[field].isoformat()

    return jsonify({
        "status": "success",
        "batch": batch
    }), 200

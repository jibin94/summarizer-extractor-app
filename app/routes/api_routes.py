from flask import Blueprint, request, jsonify
from app.services.gemini_service import summarize_text, extract_json

api_bp = Blueprint("api", __name__, url_prefix="/")

@api_bp.route("/summarize", methods=["POST"])
def summarize():
    data = request.get_json(force=True, silent=True) or {}
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"error": "Missing 'text' field"}), 400

    summary = summarize_text(text)
    return jsonify({"summary": summary})


@api_bp.route("/extract", methods=["POST"])
def extract():
    data = request.get_json(force=True, silent=True) or {}
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"error": "Missing 'text' field"}), 400

    extracted = extract_json(text)
    return jsonify(extracted)

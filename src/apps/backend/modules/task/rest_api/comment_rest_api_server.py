from flask import Blueprint, jsonify, request
from datetime import datetime

# Create blueprint
comment_blueprint = Blueprint("comments", __name__)

# Temporary in-memory data store (since DB not provided)
comments = []
comment_id_counter = 1


@comment_blueprint.route("/tasks/<int:task_id>/comments", methods=["POST"])
def add_comment(task_id):
    global comment_id_counter
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "Missing 'text' in request"}), 400

    comment = {
        "id": comment_id_counter,
        "task_id": task_id,
        "text": data["text"],
        "created_at": datetime.utcnow().isoformat(),
    }
    comments.append(comment)
    comment_id_counter += 1

    return jsonify({"message": "Comment added", "comment": comment}), 201


@comment_blueprint.route("/tasks/<int:task_id>/comments", methods=["GET"])
def get_comments(task_id):
    task_comments = [c for c in comments if c["task_id"] == task_id]
    return jsonify(task_comments), 200


@comment_blueprint.route("/comments/<int:comment_id>", methods=["PUT"])
def update_comment(comment_id):
    data = request.get_json()
    for c in comments:
        if c["id"] == comment_id:
            c["text"] = data.get("text", c["text"])
            return jsonify({"message": "Comment updated", "comment": c}), 200
    return jsonify({"error": "Comment not found"}), 404


@comment_blueprint.route("/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    global comments
    before = len(comments)
    comments = [c for c in comments if c["id"] != comment_id]
    after = len(comments)
    if before == after:
        return jsonify({"error": "Comment not found"}), 404
    return jsonify({"message": "Comment deleted"}), 200

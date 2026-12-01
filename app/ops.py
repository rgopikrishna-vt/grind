"""Operational endpoints for the host (Fly.io): a cheap health check and the deployed commit.

Neither touches the database. Fly calls /health every few seconds, and opening a Neon
connection that often would keep Neon's compute awake around the clock.
"""
import os

from flask import Blueprint, jsonify

bp = Blueprint("ops", __name__)


@bp.route("/health")
def health():
    return jsonify(status="ok")


@bp.route("/version")
def version():
    # GIT_COMMIT is baked into the image at build time (see Dockerfile and deploy-fly.yml).
    return jsonify(
        commit=os.environ.get("GIT_COMMIT", "unknown"),
        built_at=os.environ.get("BUILD_TIME", "unknown"),
        machine=os.environ.get("FLY_MACHINE_ID", ""),
        region=os.environ.get("FLY_REGION", ""),
    )

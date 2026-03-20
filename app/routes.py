from flask import Blueprint, render_template, request
from flask_login import login_required
from src.main import run_analysis

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template("home.html")


@main.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", results=False)


@main.route("/process", methods=["POST"])
@login_required
def process():

    before_b08 = request.files["before_b08"]
    before_b12 = request.files["before_b12"]
    after_b08 = request.files["after_b08"]
    after_b12 = request.files["after_b12"]

    # Define storage paths
    before_nir_path = "data/raw/before/B08.jp2"
    before_swir_path = "data/raw/before/B12.jp2"
    after_nir_path = "data/raw/after/B08.jp2"
    after_swir_path = "data/raw/after/B12.jp2"

    # Save files
    before_b08.save(before_nir_path)
    before_b12.save(before_swir_path)
    after_b08.save(after_nir_path)
    after_b12.save(after_swir_path)

    # Run pipeline
    area_stats = run_analysis(
        before_nir_path,
        before_swir_path,
        after_nir_path,
        after_swir_path,
        before_date="2024-11-03",
        after_date="2025-03-25",
    )

    return render_template(
        "dashboard.html",
        results=True,
        area_stats=area_stats
    )
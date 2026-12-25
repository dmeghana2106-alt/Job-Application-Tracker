from flask import Flask, request, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///jobs.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize database
db = SQLAlchemy(app)


class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company_name = db.Column(db.String(100), nullable=False)
    job_role = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100))
    status = db.Column(db.String(50), default="Applied")


# Display Dashboard
@app.route("/")
def home():
    return render_template("index.html")


# View all jobs
@app.route("/jobs")
def view_jobs():
    jobs = Job.query.all()

    return {
        "total_jobs": len(jobs),
        "applications": [
            {
                "id": job.id,
                "company": job.company_name,
                "role": job.job_role,
                "location": job.location,
                "status": job.status
            }
            for job in jobs
        ]
    }


# Add Job API
@app.route("/add-job", methods=["POST"])
def add_job():
    data = request.get_json(silent=True)

    # Check whether valid JSON data was received
    if not isinstance(data, dict):
        return {"error": "Invalid request data"}, 400

    company_name = data.get("company_name", "").strip()
    job_role = data.get("job_role", "").strip()
    location = data.get("location", "").strip()
    status = data.get("status", "Applied").strip()

    # Validate company name
    if not company_name:
        return {"error": "Company name is required"}, 400

    # Validate job role
    if not job_role:
        return {"error": "Job role is required"}, 400

    # Validate status
    allowed_statuses = ["Applied", "Interview", "Selected", "Rejected"]

    if status not in allowed_statuses:
        return {"error": "Invalid application status"}, 400

    # Create new job application
    new_job = Job(
        company_name=company_name,
        job_role=job_role,
        location=location,
        status=status
    )

    db.session.add(new_job)
    db.session.commit()

    return {
        "message": "Job application added successfully!",
        "company": new_job.company_name
    }, 201


# Update Job API
@app.route("/update-job/<int:job_id>", methods=["PUT"])
def update_job(job_id):
    job = db.session.get(Job, job_id)

    if job is None:
        return {"error": "Job not found"}, 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return {"error": "Invalid request data"}, 400

    new_status = data.get("status")

    allowed_statuses = ["Applied", "Interview", "Selected", "Rejected"]

    if new_status not in allowed_statuses:
        return {"error": "Invalid application status"}, 400

    job.status = new_status
    db.session.commit()

    return {
        "message": "Job status updated successfully!",
        "company": job.company_name,
        "new_status": job.status
    }


# Delete Job API
@app.route("/delete-job/<int:job_id>", methods=["DELETE"])
def delete_job(job_id):
    job = db.session.get(Job, job_id)

    if job is None:
        return {"error": "Job not found"}, 404

    db.session.delete(job)
    db.session.commit()

    return {
        "message": "Job application deleted successfully!",
        "company": job.company_name
    }


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
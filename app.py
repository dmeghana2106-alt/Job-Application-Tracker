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
    data = request.get_json()

    new_job = Job(
        company_name=data["company_name"],
        job_role=data["job_role"],
        location=data.get("location"),
        status=data.get("status", "Applied")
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

    data = request.get_json()
    job.status = data["status"]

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
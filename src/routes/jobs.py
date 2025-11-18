from flask import Blueprint, request, jsonify
from ..models.job import Job

jobs_bp = Blueprint('jobs', __name__)

@jobs_bp.route('/jobs', methods=['GET'])
def list_jobs():
    # Logic to retrieve and return job listings
    jobs = Job.query.all()
    return jsonify([job.to_dict() for job in jobs])

@jobs_bp.route('/jobs', methods=['POST'])
def create_job():
    # Logic to create a new job posting
    data = request.json
    new_job = Job(title=data['title'], description=data['description'], requirements=data['requirements'])
    new_job.save()
    return jsonify(new_job.to_dict()), 201
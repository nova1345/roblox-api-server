from flask import Flask, request, jsonify
import threading
import time
import uuid

app = Flask(__name__)

jobs = {}  # job storage

@app.route("/automate", methods=["POST"])
def automate():
    data = request.get_json()
    
    tool = data.get("tool")
    amount = data.get("amount")
    user_id = data.get("user_id")

    job_id = str(uuid.uuid4())
    jobs[job_id] = {"status": "running", "progress": {"success": 0, "errors": 0}}

    thread = threading.Thread(target=run_job, args=(job_id, tool, amount, user_id))
    thread.start()

    return jsonify({"jobId": job_id})


def run_job(job_id, tool, amount, user_id):
    for i in range(amount):
        time.sleep(1)
        jobs[job_id]["progress"]["success"] += 1
    
    jobs[job_id]["status"] = "done"


@app.route("/status/<job_id>")
def status(job_id):
    job = jobs.get(job_id)
    if not job:
        return "Job not found", 404
    return jsonify(job)


@app.route("/")
def home():
    return "Server running!"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8799)

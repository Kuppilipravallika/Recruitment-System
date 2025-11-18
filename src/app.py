from flask import Flask
from config import Config
from routes import auth, jobs, candidates

app = Flask(__name__)
app.config.from_object(Config)

app.register_blueprint(auth.bp)
app.register_blueprint(jobs.bp)
app.register_blueprint(candidates.bp)

@app.route('/')
def index():
    return "Welcome to the Recruitment System"

if __name__ == '__main__':
    app.run(debug=True)
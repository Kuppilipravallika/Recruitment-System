# Recruitment Management System

This is a simple recruitment management system built using Flask. The application allows users to manage job postings and candidates applying for those jobs.

## Features

- User authentication (login and registration)
- Job posting and management
- Candidate application management
- Responsive design with HTML, CSS, and JavaScript

## Project Structure

```
recruitment-system
├── src
│   ├── app.py                # Entry point of the application
│   ├── config.py             # Configuration settings
│   ├── models                # Database models
│   │   ├── __init__.py
│   │   ├── user.py           # User model
│   │   ├── job.py            # Job model
│   │   └── candidate.py       # Candidate model
│   ├── routes                # Application routes
│   │   ├── __init__.py
│   │   ├── auth.py           # Authentication routes
│   │   ├── jobs.py           # Job-related routes
│   │   └── candidates.py      # Candidate-related routes
│   ├── templates             # HTML templates
│   │   ├── base.html         # Base template
│   │   ├── index.html        # Homepage
│   │   ├── jobs.html         # Job listings
│   │   └── candidates.html    # Candidates information
│   ├── static                # Static files (CSS, JS)
│   │   ├── css
│   │   │   └── main.css      # Main CSS styles
│   │   └── js
│   │       └── main.js       # Main JavaScript functionality
│   └── forms.py              # Forms for user input
├── tests                     # Unit tests
│   └── test_app.py          # Tests for the application
├── requirements.txt          # Project dependencies
├── .env.example              # Example environment variables
└── README.md                 # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd recruitment-system
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

5. Set up environment variables by copying `.env.example` to `.env` and updating the values as needed.

## Usage

To run the application, execute the following command:
```
python src/app.py
```

Visit `http://127.0.0.1:5000` in your web browser to access the application.

## Contributing

Feel free to submit issues or pull requests for any improvements or bug fixes.
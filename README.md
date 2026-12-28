# Student Registration System — Flask Mini Project

A beginner-friendly Flask web application that accepts student registrations and displays the submitted records.

## Features
- Student registration form (name, email, course)
- Three GET pages: `/`, `/students`, and `/about`
- POST form handler: `/register`
- Basic validation for blank fields, email format, and duplicate email addresses
- Friendly success and error messages
- Responsive HTML/CSS templates

## Project structure
```text
student-registration-system-flask/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── index.html
│   ├── students.html
│   └── about.html
└── static/
    └── style.css
```

## Run locally
1. Install Python 3.9 or newer.
2. Create and activate a virtual environment (recommended).
3. Install dependencies: `pip install -r requirements.txt`
4. Start the app: `python app.py`
5. Open `http://127.0.0.1:5000` in your browser.

## Routes
| Route | Method | Purpose |
|---|---|---|
| `/` | GET | Show registration form |
| `/register` | POST | Validate and add a student |
| `/students` | GET | Display registered students |
| `/about` | GET | Explain the project |

## Testing checklist
- Submit a valid name, email, and course.
- Submit with one or more fields blank.
- Enter an invalid email address.
- Submit the same email twice.
- Open `/students` and `/about`.

## Google Colab
Open `Student_Registration_System.ipynb` from the repository in Google Colab and run its cells from top to bottom.

## Important limitations
This is a classroom demonstration. Student records are kept in a Python list and are lost when the app stops or restarts. There is no database, authentication, or production security. Do not store real student personal data in this demo.

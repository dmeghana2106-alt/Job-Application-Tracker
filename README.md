# CareerTrack – Job Application Management System

CareerTrack is a web-based Job Application Management System developed using Python and Flask. It helps job seekers organize, track, and manage their job applications from one dashboard.

## Features

- Add new job applications.
- View all job applications.
- Update application status.
- Delete job applications.
- Search applications by company name or job role.
- Filter applications by status.
- Dashboard statistics.
- Input validation and error handling.
- Store application data using SQLite.
- Professional and responsive user interface.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML
- CSS
- JavaScript
- REST API
- Git and GitHub

## Application Statuses

- Applied
- Interview
- Selected
- Rejected

## Project Structure

```text
Job-Application-Tracker/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── instance/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/dmeghana2106-alt/Job-Application-Tracker.git
```

### 2. Open the project folder

```bash
cd Job-Application-Tracker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /jobs | View all applications |
| POST | /add-job | Add an application |
| PUT | /update-job/<id> | Update application status |
| DELETE | /delete-job/<id> | Delete an application |

## Testing

The application was manually tested for:

- Adding valid applications.
- Rejecting empty required fields.
- Updating application statuses.
- Deleting applications.
- Searching by company and job role.
- Filtering by application status.
- Checking dashboard statistics.

## Learning Outcomes

Through this project, I gained practical experience in:

- Python backend development.
- Flask web application development.
- REST API implementation.
- Database operations using SQLite.
- Frontend and backend integration.
- Input validation and error handling.
- Functional testing and negative testing.
- Git and GitHub version control.

## Author

**D. Meghana**

GitHub: https://github.com/dmeghana2106-alt

## Application Screenshots

### 1. CareerTrack Dashboard
![CareerTrack Dashboard](CareerTrack-Screenshots/dashboard.png)

### 2. Job Applications
![Job Applications](CareerTrack-Screenshots/application.png)
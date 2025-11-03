# 🧠 Student Management API (Flask + MySQL)

A simple RESTful API built with **Flask** and **MySQL** for managing student records.

---

## 🚀 Features

- View all students (`GET /students`)
- Retrieve a single student (`GET /students/<id>`)
- Add a new student (`POST /students`)
- Update student info (`PUT /students/<id>`)
- Delete a student (`DELETE /students/<id>`)
- Home route (`GET /`) to verify server status

---

## 🏗️ Project Structure

```
Flask_API/
│
├── app.py                 # Main Flask entry point
├── config.py              # DB configuration
├── requirements.txt       # Dependencies list
├── .gitignore             # Ignored files/folders
│
├── database/
│   └── db_connection.py   # DB connection helper
│
├── models/
│   └── student_model.py   # CRUD logic
│
├── routes/
│   └── student_routes.py  # API routes
│
└── utils/
    └── helpers.py         # Optional utilities
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repo
```bash
git clone https://github.com/<your-username>/Flask_API.git
cd Flask_API
```

### 2️⃣ Create a virtual environment
```bash
python -m venv .venv
.\.venv\Scripts\activate
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure database
In **`config.py`**, set your MySQL credentials and DB name:
```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "student_db"
}
```

### 5️⃣ Run the app
```bash
python app.py
```

Then open:
```
http://127.0.0.1:5000/
```

or the routes endpoint:
```
http://127.0.0.1:5000/students
```

---

## 🧰 Tech Stack

- **Backend:** Python, Flask  
- **Database:** MySQL  
- **Tools:** SQL Workbench, Postman, VS Code  


> 🟢 Tip: Add new dependencies using  
> `pip install <package>` then update the file with  
> `pip freeze > requirements.txt`

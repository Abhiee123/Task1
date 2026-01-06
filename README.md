![alt text](image-2.png)
#  Pet Store API Flow

This document outlines the step-by-step lifecycle of a request in the Pet Store application, from initialization to the final response.

---

### 1️⃣ Application starts
**When you run the project, `main.py` starts the FastAPI application.**
It connects to the MySQL database, creates tables if they don’t exist, and loads all API routes.



---

### 2️⃣ User sends a request
**A user (browser, Swagger UI, Postman, etc.) sends a request.**
Examples of requests include:
* `GET /pets` to see all pets
* `POST /pets` to add a new pet



---

### 3️⃣ Route is matched
**FastAPI looks into `routes.py` to find the handler.**
It determines which function should handle that specific URL and HTTP method.


---

### 4️⃣ Data is validated
**If the request contains data (POST, PUT, PATCH), `schemas.py` validates it.**
The validation process includes:
* Checking required fields
* Checking data types
* Applying rules (minimum length, positive values, etc.)


---

### 5️⃣ Database logic runs
**The route calls `crud.py`, where the actual business logic lives.**
Operations performed here include:
* Fetch pets
* Create a pet
* Update a pet
* Delete a pet


---

### 6️⃣ Database communicates with MySQL
**Using SQLAlchemy models (`models.py`) and the database connection (`database.py`).**
Python objects are converted into SQL queries and executed on MySQL.



---

### 7️⃣ Response is returned
**The result is converted into a clean JSON response.**
This JSON is sent back to the user.



---

### 8️⃣ Everything is logged
**During all important steps, `logging.py` records logs.**
It records:
* What action happened
* Whether it succeeded or failed

**Logs are written to both:**
1.  **Terminal** (console)
2.  **Log file** (`logs/app.log`)


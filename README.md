# PyCryptAuth
```
 .oPYo.        .oPYo.                       o       .oo          o  8      
 8    8        8    8                       8      .P 8          8  8      
o8YooP' o    o 8      oPYo. o    o .oPYo.  o8P    .P  8 o    o  o8P 8oPYo. 
 8      8    8 8      8  `' 8    8 8    8   8    oPooo8 8    8   8  8    8 
 8      8    8 8    8 8     8    8 8    8   8   .P    8 8    8   8  8    8 
 8      `YooP8 `YooP' 8     `YooP8 8YooP'   8  .P     8 `YooP'   8  8    8 
:..::::::....8 :.....:..:::::....8 8 ....:::..:..:::::..:.....:::..:..:::..
::::::::::ooP'.:::::::::::::::ooP'.8 ::::::::::::::::::::::::::::::::::::::
::::::::::...:::::::::::::::::...::..::::::::::::::::::::::::::::::::::::::
```
A simple and secure Flask API for user signup, login, and authentication using MongoDB, bcrypt, and JWT.
## ⚙️ Tech Stack

- Python 3.x  
- Flask  
- PyMongo  
- bcrypt  
- JWT (JSON Web Token)  
- MongoDB  

---

## 📌 Features

- Secure user registration with password hashing  
- User login with hashed password verification  
- JWT-based token generation  
- Protected user panel requiring authentication  

---

## 🚀 Getting Started

Make sure MongoDB is installed and running locally.

### 1. Install Dependencies:
bash
pip install flask pymongo bcrypt pyjwt
2. Run the App
bash
Copy
Edit
python app.py
The server will run at http://localhost:8001.

📮 API Endpoints
🔹 POST /api/v1/domain/signup-Form
Register a new user.

Form Data:
{
  "username": "yourUsername",
  "email": "you@example.com",
  "password": "yourPassword"
}
🔹 POST /api/v1/Login
Login and receive a JWT token.

Form Data:

{
  "username": "yourUsername",
  "password": "yourPassword"
}
Response:
```
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1..."
}
```
🔹 POST /api/v1/user/panel
Access the user panel (JWT protected).

Headers:
Authorization: Bearer <your_token_here>
⚠️ Security Notes
Hardcoded salt in bcrypt is insecure. It's recommended to use bcrypt.gensalt() per user.

The secret_key should be stored securely (e.g., in an .env file) and not hardcoded.

📂 MongoDB Structure
Database: Sh4z0
Collection: api2

```
{
  "username": "yourUsername",
  "email": "you@example.com",
  "password": "$2b$12$..."
}
```

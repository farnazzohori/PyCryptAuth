from flask import Flask, request, jsonify
from pymongo import MongoClient
import bcrypt
import jwt
import datetime


app=Flask(__name__)
client=MongoClient("mongodb://localhost:27017/")
db=client["Sh4z0"]
collection=db["api2"]

secret_key='password'

salt=b"$2b$12$abcdefghijklmnopqrstuvwxzABCDEFGHIJKLMNOPQRSTU"

def hashes(password):
    hashed_password = bcrypt.hashpw(password.encode('utf8'), salt)
    return hashed_password.decode('utf-8') 
   #print(hashed_password)'''

@app.route('/api/v1/domain/signup-Form',methods=['POST'])
def signup():
   username = request.form.get('username')
   email = request.form.get('email')
   password = request.form.get('password')
   hashed_password = hashes(password)
   
   find=collection.find_one({"username": username})
   
   if find is None:
      new_user = {
            "username": username,
            "email": email,
            "password": hashed_password 
      }
      collection.insert_one(new_user)
      
      return jsonify({"message": "User successfully registered!"}), 201

   else:
      return jsonify({"message": "User is exited"}), 404

@app.route('/api/v1/Login',methods=['POST'])
def login():
   username = request.form.get('username')
   password = request.form.get('password')
   hashed_password = hashes(password)
   
   if username=='admin' :
      role='admin'
   else:
      role='user'
      
   find=collection.find_one({"username": username})
   if find and bcrypt.checkpw(password.encode('utf8'), find['password']):

      payload={ 'username':username,
               'role':role,
               'exp':datetime.datetime.utcnow()+datetime.timedelta(hours=1)
      }
      token=jwt.encode(payload,secret_key,algorithm='HS256')
      return jsonify({'token':token.decode('utf-8')}),200

   else:
      return jsonify ({"message":"Login n not ok"}),401

@app.route('/api/v1/user/panel',methods=['POST'])
def my_panel():
   auth_header = request.headers.get('Authorization')
   
   if not auth_header or not auth_header.startswith('Bearer'):
      return jsonify({'message':'401'}),401  

   token = auth_header.split(" ")[1]
   try:
      decoded=jwt.decode(token, secret_key,algorithms=['HS256'])
      role.decoded.get('role')
      print(role)
      
   except Exception as e:
      return 0 #jsonify(x{'message':"error":str(e)}),401

if __name__ =='__main__':
   app.run(debug=True,port=8001)
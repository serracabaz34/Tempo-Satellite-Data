'''

from services.weather_service import update_weather
from fastapi import FastAPI
from routers import fastapi_tempo
from routers import fastapi_openweather
#from routers import fastapi_predict
from routers import fastapi_suggestion
import os
from ml.predictor import load_model

BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "ml", "aqi_model.pkl") 
model = load_model("ml/aqi_model.pkl")


 # tempo.py dosyanın yolu

app = FastAPI()


# Router’ı ekle
app.include_router(fastapi_tempo.router)
app.include_router(fastapi_openweather.router)
#app.include_router(fastapi_predict.router)
app.include_router(fastapi_suggestion.router)
'''
'''
from services.weather_service import update_weather
from fastapi import FastAPI, HTTPException
from routers import fastapi_tempo
from routers import fastapi_openweather
# from routers import fastapi_predict
from routers import fastapi_suggestion
from pydantic import BaseModel
import mysql.connector
from mysql.connector import Error
import os
from ml.predictor import load_model

# -------------------------------
# 📂 Model Yolu
# -------------------------------

# -------------------------------
# 🚀 FastAPI Uygulaması
# -------------------------------
app = FastAPI()

# Router’ları ekle
app.include_router(fastapi_tempo.router)
app.include_router(fastapi_openweather.router)
# app.include_router(fastapi_predict.router)
app.include_router(fastapi_suggestion.router)


# -------------------------------
# 📌 MySQL Bağlantısı
# -------------------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",      # MySQL sunucun
        user="root",           # MySQL kullanıcı adı
        password="parolan",    # MySQL şifren
        database="senin_db"    # kendi veritabanı ismin
    )

# -------------------------------
# 📌 Kullanıcı Modeli
# -------------------------------
class User(BaseModel):
    name: str
    surname: str
    username: str
    password: str

# -------------------------------
# 📌 Signup Endpoint
# -------------------------------
@app.post("/signup")
async def signup(user: User):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO users (first_name, last_name, username, password)
        VALUES (%s, %s, %s, %s)
        """
        values = (user.name, user.surname, user.username, user.password)

        cursor.execute(sql, values)
        conn.commit()

        return {"message": "Kayıt başarılı"}

    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=400, detail="Kullanıcı adı zaten var olabilir.")
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
'''
'''
from services.weather_service import update_weather
from fastapi import FastAPI, HTTPException
from routers import fastapi_tempo
from routers import fastapi_openweather
# from routers import fastapi_predict
from routers import fastapi_suggestion
from pydantic import BaseModel
import mysql.connector
from mysql.connector import Error
import os
from fastapi.middleware.cors import CORSMiddleware

# from ml.predictor import load_model

# -------------------------------
# 📂 Model Yolu (şimdilik kapalı)
# -------------------------------
"""
BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "ml", "aqi_model.pkl")
model = load_model(MODEL_PATH)
"""

# -------------------------------
# 🚀 FastAPI Uygulaması
# -------------------------------
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # frontend adresi
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Router’ları ekle
app.include_router(fastapi_tempo.router)
app.include_router(fastapi_openweather.router)
# app.include_router(fastapi_predict.router)
app.include_router(fastapi_suggestion.router)


# -------------------------------
# 📌 MySQL Bağlantısı
# -------------------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",      # MySQL sunucun
        user="root",           # MySQL kullanıcı adı
        password="Serra133705ç*",    # MySQL şifren
        database="yeniveritabani"    # kendi veritabanı ismin
    )


# -------------------------------
# 📌 Kullanıcı Modeli
# -------------------------------
class User(BaseModel):
    name: str | None = None     # signup için
    surname: str | None = None  # signup için
    username: str
    password: str


# -------------------------------
# 📌 Signup Endpoint
# -------------------------------
@app.post("/signup")
async def signup(user: User):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO users (first_name, last_name, username, password)
        VALUES (%s, %s, %s, %s)
        """
        values = (user.name, user.surname, user.username, user.password)

        cursor.execute(sql, values)
        conn.commit()

        return {"message": "Kayıt başarılı"}

    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=400, detail="Kullanıcı adı zaten var olabilir.")
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# -------------------------------
# 📌 Login Endpoint
# -------------------------------
@app.post("/login")
async def login(user: User):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        sql = "SELECT * FROM users WHERE username = %s AND password = %s"
        cursor.execute(sql, (user.username, user.password))
        db_user = cursor.fetchone()

        if not db_user:
            raise HTTPException(status_code=401, detail="Kullanıcı adı veya şifre yanlış!")

        return {
            "success": True,
            "user_id": db_user["id"],
            "name": db_user["first_name"],
            "surname": db_user["last_name"],
            "username": db_user["username"]
        }

    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=500, detail="Veritabanı hatası!")
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
'''
'''
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import mysql.connector
from mysql.connector import Error
import os

# -------------------------------
# 🚀 FastAPI Uygulaması
# -------------------------------
app = FastAPI()

# -------------------------------
# 📌 CORS Middleware (frontend ile iletişim)
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # test için tüm originlere izin, prod’da frontend URL’si yaz
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# 📌 Frontend Static Dosyaları
# -------------------------------
# frontend klasörü içinde signup.html, login.html, forgot-password.html vb. olmalı
app.mount("/static", StaticFiles(directory="C:/Users/serra/luck"), name="static")

# -------------------------------
# 📌 MySQL Bağlantısı
# -------------------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Serra133705ç*",
        database="yeniveritabani"
    )

# -------------------------------
# 📌 Kullanıcı Modeli
# -------------------------------
class User(BaseModel):
    name: str | None = None
    surname: str | None = None
    username: str
    password: str | None = None  # şifre unutma için None olabilir

class ForgotPasswordRequest(BaseModel):
    username: str

class ResetPasswordRequest(BaseModel):
    username: str
    new_password: str
    confirm_password: str

# -------------------------------
# 📌 Signup Endpoint
# -------------------------------
@app.post("/signup")
async def signup(user: User):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = """
        INSERT INTO users (first_name, last_name, username, password)
        VALUES (%s, %s, %s, %s)
        """
        values = (user.name, user.surname, user.username, user.password)
        cursor.execute(sql, values)
        conn.commit()
        return {"message": "Kayıt başarılı"}
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=400, detail="Kullanıcı adı zaten var olabilir.")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# -------------------------------
# 📌 Login Endpoint
# -------------------------------
@app.post("/login")
async def login(user: User):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT * FROM users WHERE username = %s AND password = %s"
        cursor.execute(sql, (user.username, user.password))
        db_user = cursor.fetchone()
        if not db_user:
            raise HTTPException(status_code=401, detail="Kullanıcı adı veya şifre yanlış!")
        return {
            "success": True,
            "user_id": db_user["id"],
            "name": db_user["first_name"],
            "surname": db_user["last_name"],
            "username": db_user["username"]
        }
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=500, detail="Veritabanı hatası!")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# -------------------------------
# 📌 Forgot Password Endpoint (Kullanıcı Kontrol)
# -------------------------------
@app.post("/forgot-password")
async def forgot_password(data: ForgotPasswordRequest):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT * FROM users WHERE username = %s"
        cursor.execute(sql, (data.username,))
        db_user = cursor.fetchone()
        if not db_user:
            raise HTTPException(status_code=404, detail="User not found")
        return {"message": "User found"}
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=500, detail="Veritabanı hatası!")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# -------------------------------
# 📌 Reset Password Endpoint
# -------------------------------
@app.post("/reset-password")
async def reset_password(data: ResetPasswordRequest):
    if data.new_password != data.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "UPDATE users SET password = %s WHERE username = %s"
        cursor.execute(sql, (data.new_password, data.username))
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="User not found")
        return {"message": "Password updated successfully"}
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=500, detail="Veritabanı hatası!")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
'''
'''
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import mysql.connector
from mysql.connector import Error
import os

# Routers
from routers import fastapi_tempo
from routers import fastapi_openweather
from routers import fastapi_suggestion
# from routers import fastapi_predict  # istersen açabilirsin

# -------------------------------
# 🚀 FastAPI Uygulaması
# -------------------------------
app = FastAPI()

# -------------------------------
# 📌 CORS Middleware
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # test için tüm originler, prod’da frontend URL yaz
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# 📌 Frontend Static Dosyaları
# -------------------------------
# HTML dosyalarının bulunduğu klasör
app.mount("/static", StaticFiles(directory="C:/Users/serra/luck"), name="static")

# -------------------------------
# 📌 Router’ları ekle
# -------------------------------
app.include_router(fastapi_tempo.router)
app.include_router(fastapi_openweather.router)
# app.include_router(fastapi_predict.router)
app.include_router(fastapi_suggestion.router)

# -------------------------------
# 📌 MySQL Bağlantısı
# -------------------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Serra133705ç*",
        database="yeniveritabani"
    )

# -------------------------------
# 📌 Kullanıcı Modelleri
# -------------------------------
class User(BaseModel):
    name: str | None = None
    surname: str | None = None
    username: str
    password: str | None = None  # şifre unutma için None olabilir

class ForgotPasswordRequest(BaseModel):
    username: str

class ResetPasswordRequest(BaseModel):
    username: str
    new_password: str
    confirm_password: str

# -------------------------------
# 📌 Signup Endpoint
# -------------------------------
@app.post("/signup")
async def signup(user: User):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = """
        INSERT INTO users (first_name, last_name, username, password)
        VALUES (%s, %s, %s, %s)
        """
        values = (user.name, user.surname, user.username, user.password)
        cursor.execute(sql, values)
        conn.commit()
        return {"message": "Kayıt başarılı"}
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=400, detail="Kullanıcı adı zaten var olabilir.")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# -------------------------------
# 📌 Login Endpoint
# -------------------------------
@app.post("/login")
async def login(user: User):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT * FROM users WHERE username = %s AND password = %s"
        cursor.execute(sql, (user.username, user.password))
        db_user = cursor.fetchone()
        if not db_user:
            raise HTTPException(status_code=401, detail="Kullanıcı adı veya şifre yanlış!")
        return {
            "success": True,
            "user_id": db_user["id"],
            "name": db_user["first_name"],
            "surname": db_user["last_name"],
            "username": db_user["username"]
        }
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=500, detail="Veritabanı hatası!")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# -------------------------------
# 📌 Forgot Password Endpoint
# -------------------------------
@app.post("/forgot-password")
async def forgot_password(data: ForgotPasswordRequest):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT * FROM users WHERE username = %s"
        cursor.execute(sql, (data.username,))
        db_user = cursor.fetchone()
        if not db_user:
            raise HTTPException(status_code=404, detail="User not found")
        return {"message": "User found"}
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=500, detail="Veritabanı hatası!")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# -------------------------------
# 📌 Reset Password Endpoint
# -------------------------------
@app.post("/reset-password")
async def reset_password(data: ResetPasswordRequest):
    if data.new_password != data.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "UPDATE users SET password = %s WHERE username = %s"
        cursor.execute(sql, (data.new_password, data.username))
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="User not found")
        return {"message": "Password updated successfully"}
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=500, detail="Veritabanı hatası!")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
'''
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import mysql.connector
from mysql.connector import Error
import os

# Routers
from routers import fastapi_tempo
from routers import fastapi_openweather
from routers import fastapi_suggestion

# from routers import fastapi_predict  # istersen açabilirsin

# -------------------------------
# 🚀 FastAPI Uygulaması
# -------------------------------
app = FastAPI()

# -------------------------------
# 📌 CORS Middleware
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # test için tüm originler, prod’da frontend URL yaz
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# 📌 Frontend Static Dosyaları
# -------------------------------
# HTML dosyalarının bulunduğu klasör
app.mount("/static", StaticFiles(directory="C:/Users/serra/luck"), name="static")

# -------------------------------
# 📌 Router’ları ekle
# -------------------------------
app.include_router(fastapi_tempo.router)
app.include_router(fastapi_openweather.router)
# app.include_router(fastapi_predict.router)
app.include_router(fastapi_suggestion.router)

# -------------------------------
# 📌 MySQL Bağlantısı
# -------------------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Serra133705ç*",
        database="yeniveritabani"
    )

# -------------------------------
# 📌 Kullanıcı Modelleri
# -------------------------------
class User(BaseModel):
    name: str | None = None
    surname: str | None = None
    username: str
    password: str | None = None  # şifre unutma için None olabilir

class ForgotPasswordRequest(BaseModel):
    username: str

class ResetPasswordRequest(BaseModel):
    username: str
    new_password: str
    confirm_password: str

# -------------------------------
# 📌 Signup Endpoint
# -------------------------------
@app.post("/signup")
async def signup(user: User):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = """
        INSERT INTO users (first_name, last_name, username, password)
        VALUES (%s, %s, %s, %s)
        """
        values = (user.name, user.surname, user.username, user.password)
        cursor.execute(sql, values)
        conn.commit()
        return {"message": "Kayıt başarılı"}
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=400, detail="Kullanıcı adı zaten var olabilir.")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# -------------------------------
# 📌 Login Endpoint
# -------------------------------
@app.post("/login")
async def login(user: User):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT * FROM users WHERE username = %s AND password = %s"
        cursor.execute(sql, (user.username, user.password))
        db_user = cursor.fetchone()
        if not db_user:
            raise HTTPException(status_code=401, detail="Kullanıcı adı veya şifre yanlış!")
        return {
            "success": True,
            "user_id": db_user["id"],
            "name": db_user["first_name"],
            "surname": db_user["last_name"],
            "username": db_user["username"]
        }
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=500, detail="Veritabanı hatası!")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# -------------------------------
# 📌 Forgot Password Endpoint
# -------------------------------
@app.post("/forgot-password")
async def forgot_password(data: ForgotPasswordRequest):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT * FROM users WHERE username = %s"
        cursor.execute(sql, (data.username,))
        db_user = cursor.fetchone()
        if not db_user:
            raise HTTPException(status_code=404, detail="User not found")
        return {"message": "User found"}
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=500, detail="Veritabanı hatası!")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# -------------------------------
# 📌 Reset Password Endpoint
# -------------------------------
@app.post("/reset-password")
async def reset_password(data: ResetPasswordRequest):
    if data.new_password != data.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "UPDATE users SET password = %s WHERE username = %s"
        cursor.execute(sql, (data.new_password, data.username))
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="User not found")
        return {"message": "Password updated successfully"}
    except Error as e:
        print("DB Error:", e)
        raise HTTPException(status_code=500, detail="Veritabanı hatası!")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
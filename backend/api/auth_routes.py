from fastapi import APIRouter, HTTPException, Body

from backend.database.database import get_cursor, close_connection
from backend.auth.password import hash_password, verify_password
from backend.auth.jwt_handler import create_access_token

router = APIRouter()


@router.post("/register")
def register(payload: dict = Body(...)):
    """Register a new user. Expects {name, email, password}."""

    name = payload.get("name")

    email = payload.get("email")

    password = payload.get("password")

    if not email or not password:

        raise HTTPException(status_code=400, detail="Missing email or password")

    try:

        conn, cursor = get_cursor()

        # check exists
        cursor.execute("SELECT id FROM users WHERE email=?", (email,))

        if cursor.fetchone():

            close_connection(conn)

            raise HTTPException(status_code=400, detail="User already exists")

        pwd_hash = hash_password(password)

        cursor.execute(

            "INSERT INTO users(name, email, password_hash) VALUES(?,?,?)",

            (name, email, pwd_hash)

        )

        conn.commit()

        user_id = cursor.lastrowid

        close_connection(conn)

        return {"id": user_id, "email": email}

    except Exception as e:

        raise HTTPException(status_code=500, detail=str(e))


@router.post("/login")
def login(payload: dict = Body(...)):
    """Login returns access_token. Expects {email, password}."""

    email = payload.get("email")

    password = payload.get("password")

    if not email or not password:

        raise HTTPException(status_code=400, detail="Missing email or password")

    try:

        conn, cursor = get_cursor()

        cursor.execute("SELECT id, password_hash FROM users WHERE email=?", (email,))

        row = cursor.fetchone()

        if not row:

            close_connection(conn)

            raise HTTPException(status_code=400, detail="Invalid credentials")

        user_id = row["id"]

        pwd_hash = row["password_hash"]

        if not verify_password(password, pwd_hash):

            close_connection(conn)

            raise HTTPException(status_code=400, detail="Invalid credentials")

        token = create_access_token(user_id=user_id, email=email)

        close_connection(conn)

        return {"access_token": token, "token_type": "bearer"}

    except HTTPException:

        raise

    except Exception as e:

        raise HTTPException(status_code=500, detail=str(e))

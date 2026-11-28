
import pytest
from .database import client, session
from app import schemas
from jose import jwt
from app.config import settings

def test_root(client):
    response = client.get("/")
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_create_user(client):
    user_data = {
        "email": "bikram@example.com",
        "password": "testpassword"
    }
    response = client.post("/users/", json=user_data)# in testing redirect donot happen so must use /users/ path if you use /users it will throw error
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 201
    assert response.json()["email"] == user_data["email"]

def  test_login_user(client,test_user):
    # user_data = {
    #     "username": "bikram@example.com",
    #     "password": "testpassword"
    # }
    response = client.post("/login", data={"username":test_user["email"], "password":test_user["password"]})
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 200
    try:
        token = schemas.AccessToken(**response.json())
    except Exception as err:
        pytest.fail(f"Response JSON does not match AccessToken schema: {err}")
    payload=jwt.decode(token.access_token,settings.secret_key,algorithms=[settings.algorithm])
    assert payload["user_id"]==test_user["email"]
    assert "access_token" in response.json()

@pytest.mark.parametrize("email,password,status_code",[
    ("bikram@example.com", "wrongpassword", 403),
    ("nonexistent@example.com", "password", 403)
])
def test_incorrect_login(client, test_user,email, password, status_code):
    response= client.post("/login", data={"username": email, "password": password})
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == status_code
    assert response.json()["detail"] == "Invalid Credentials"
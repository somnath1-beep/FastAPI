import re

import pytest

import pytest

from app import schemas



def create_posts(authorized_client):
    post_data = {
            "title": "Test Post",
            "content": "This is a test post."
        }
    for i in range(4):
        post_data["title"] = f"Test Post {i+1}"
        post_data["content"] = f"This is test post, number {i+1}."
        authorized_client.post("/posts/", json=post_data)

def test_create_post(authorize_client):
    post_data = {
        "title": "Test Post",
        "content": "This is a test post."
    }
    response = authorize_client.post("/posts/", json=post_data)
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 201
    assert response.json()["title"] == post_data["title"]
    assert response.json()["content"] == post_data["content"]

def test_get_all_posts(authorize_client):
    create_posts(authorize_client)  # Create a post before retrieving all posts
    response = authorize_client.get("/posts/")
    #print("Response status code:", response.status_code)
    payload = response.json()
    try:
        schemas.VoteResponse(**payload[0])  # Validate the first post in the response
    except Exception as err:
        pytest.fail(f"Response JSON does not match VoteResponse schema: {err}")
    # for post in payload:
    #     print (post)
    assert response.status_code == 202

def test_unauthorized_get_all_posts(client):
    response = client.get("/posts/")
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"

def test_unauthorized_get_post_by_id(client):
    response = client.get("/posts/1")
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"

def test_get_post_by_id(authorize_client):
    create_posts(authorize_client)  # Create a post before retrieving it by ID
    response = authorize_client.get("/posts/1")
    #print("Response status code:", response.status_code)
    payload = response.json()
    try:
        schemas.VoteResponse(**payload)  # Validate the post in the response
    except Exception as err:
        pytest.fail(f"Response JSON does not match VoteResponse schema: {err}")
    #print(payload)
    assert response.status_code == 302

def test_get_post_by_id_not_found(authorize_client):
    response = authorize_client.get("/posts/999")  # Assuming post with ID 999 does not exist
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 404
    assert response.json()["detail"] == "Post not found"

def test_get_post_by_id_not_owner(authorize_client, client):
    # Create a post with the authorized client (test_user)
    create_posts(authorize_client)
    
    # Create a new user and log in with that user
    new_user_data = {
        "email": "newuser@example.com",
        "password": "password"
    }
    response = client.post("/users/", json=new_user_data)
    new_user_id = response.json()["id"]

    # Try to retrieve the post by ID with the new user
    response = client.get(f"/posts/1")
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 302
    #assert response.json()["detail"] == "Not authorized to access this post"
def test_unauthorized_create_post(client):
    post_data = {
        "title": "Test Post",
        "content": "This is a test post."
    }
    response = client.post("/posts/", json=post_data)
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"

def test_unauthorized_delete_post(client):#unauthorize mean user without token or user who is not owner of the post
    response = client.delete("/posts/1")
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"

def test_delete_post(authorize_client):
    create_posts(authorize_client)  # Create a post before deleting it
    response = authorize_client.delete("/posts/1")
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 200

def test_delete_post_not_found(authorize_client):
    response = authorize_client.delete("/posts/999")  # Assuming post with ID 999 does not exist
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 404

def test_delete_other_user_post(authorize_client):
    create_posts(authorize_client)  # Create a post with the authorized client (test_user)
    authorize_client.headers.update({"Authorization": "Bearer invalid_token"})
    # Try to delete the post with the new user
    response = authorize_client.delete("/posts/1")
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 401
    #assert response.json()["detail"] == "Not authorized to delete this post"

def test_update_post(authorize_client):
    create_posts(authorize_client)  # Create a post before updating it
    updated_post_data = {
        "title": "Updated Test Post",
        "content": "This is an updated test post."
    }
    response = authorize_client.put("/posts/1", json=updated_post_data)
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 201  
    assert response.json()["title"] == updated_post_data["title"]
    assert response.json()["content"] == updated_post_data["content"]   

def test_update_post_not_found(authorize_client):
    updated_post_data = {
        "title": "Updated Test Post",
        "content": "This is an updated test post."
    }
    response = authorize_client.put("/posts/999", json=updated_post_data)  # Assuming post with ID 999 does not exist
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 404
    assert response.json()["detail"] == "Post not found"

def test_update_other_user_post(authorize_client):
    create_posts(authorize_client)  # Create a post with the authorized client (test_user)
    authorize_client.headers.update({"Authorization": "Bearer invalid_token"})
    updated_post_data = {
        "title": "Updated Test Post",
        "content": "This is an updated test post." 
    }
    # Try to update the post with the new user
    response = authorize_client.put("/posts/1", json=updated_post_data) 
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 401
    assert response.json()["detail"] == "not valid credentials"

def test_unauthorized_update_post(client):
    updated_post_data = {
        "title": "Updated Test Post",
        "content": "This is an updated test post."
    }
    response = client.put("/posts/1", json=updated_post_data)
    #print("Response status code:", response.status_code)
    #print("Response JSON:", response.json())
    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"

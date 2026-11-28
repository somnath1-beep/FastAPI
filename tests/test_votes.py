import pytest

def test_vote_post(authorize_client):
    # Create a post to vote on
    post_data = {
        "title": "Vote Test Post",
        "content": "This is a test post for voting."
    }
    create_response = authorize_client.post("/posts/", json=post_data)
    assert create_response.status_code == 201
    post_id = create_response.json()["id"]

    # Vote on the created post
    vote_data = {
        "post_id": post_id,
        "dir": 1  # Assuming 1 means upvote
    }
    vote_response = authorize_client.post("/vote/", json=vote_data)
    #print("Vote Response status code:", vote_response.status_code)
    #print("Vote Response JSON:", vote_response.json())
    assert vote_response.status_code == 201
    assert vote_response.json()["post_id"] == post_id
    assert vote_response.json()["user_id"] == 1  # Assuming the test user has ID 1

def test_vote_post_not_found(authorize_client):
    # Attempt to vote on a non-existent post
    vote_data = {
        "post_id": 999,  # Assuming post with ID 999 does not exist
        "dir": 1
    }
    vote_response = authorize_client.post("/vote/", json=vote_data)
    #print("Vote Response status code:", vote_response.status_code)
    #print("Vote Response JSON:", vote_response.json())
    assert vote_response.status_code == 404
    assert vote_response.json()["detail"] == "post not found for voting"

def test_vote_duplicate(authorize_client):
    # Create a post to vote on
    post_data = {
        "title": "Duplicate Vote Test Post",
        "content": "This is a test post for duplicate voting."
    }
    create_response = authorize_client.post("/posts/", json=post_data)
    assert create_response.status_code == 201
    post_id = create_response.json()["id"]

    # Vote on the created post
    vote_data = {
        "post_id": post_id,
        "dir": 1  # Assuming 1 means upvote
    }
    first_vote_response = authorize_client.post("/vote/", json=vote_data)
    assert first_vote_response.status_code == 201

    # Attempt to vote again on the same post (duplicate vote)
    duplicate_vote_response = authorize_client.post("/vote/", json=vote_data)
    #print("Duplicate Vote Response status code:", duplicate_vote_response.status_code)
    #print("Duplicate Vote Response JSON:", duplicate_vote_response.json())
    assert duplicate_vote_response.status_code == 409
    assert duplicate_vote_response.json()["detail"] == "Duplicate action"

def test_unauthorize_vote(authorize_client):
    # Create a post to vote on
    post_data = {
        "title": "Unauthorized Vote Test Post",
        "content": "This is a test post for unauthorized voting."
    }
    create_response = authorize_client.post("/posts/", json=post_data)
    assert create_response.status_code == 201
    post_id = create_response.json()["id"]

    # Attempt to vote without authorization
    authorize_client.headers.update({"Authorization": "Bearer invalid_token"})
    vote_data = {
        "post_id": post_id,
        "dir": 1
    }
    unauthorized_vote_response = authorize_client.post("/vote/", json=vote_data)
    #print("Unauthorized Vote Response status code:", unauthorized_vote_response.status_code)
    #print("Unauthorized Vote Response JSON:", unauthorized_vote_response.json())
    assert unauthorized_vote_response.status_code == 401
    assert unauthorized_vote_response.json()["detail"] == "not valid credentials"

def test_delete_vote(authorize_client):
    # Create a post to vote on
    post_data = {
        "title": "Delete Vote Test Post",
        "content": "This is a test post for deleting a vote."
    }
    create_response = authorize_client.post("/posts/", json=post_data)
    assert create_response.status_code == 201
    post_id = create_response.json()["id"]

    # Vote on the created post
    vote_data = {
        "post_id": post_id,
        "dir": 1  # Assuming 1 means upvote
    }
    vote_response = authorize_client.post("/vote/", json=vote_data)
    assert vote_response.status_code == 201

    # Delete the vote
    delete_vote_data = {
        "post_id": post_id,
        "dir": 0  # Assuming 0 means delete vote
    }
    delete_vote_response = authorize_client.post("/vote/", json=delete_vote_data)
    #print("Delete Vote Response status code:", delete_vote_response.status_code)
    #print("Delete Vote Response JSON:", delete_vote_response.json())
    assert delete_vote_response.status_code == 201
    assert delete_vote_response.json()["message"] == "vote deleted"

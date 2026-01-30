def test_create_task(client):
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "completed": False
    }
    response = client.post("/tasks", json=task_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["description"] == task_data["description"]
    assert data["completed"] == task_data["completed"]
    assert "id" in data
    assert "created_at" in data


def test_create_task_minimal(client):
    task_data = {
        "title": "Minimal Task"
    }
    response = client.post("/tasks", json=task_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["description"] is None
    assert data["completed"] is False
    assert "id" in data


def test_get_tasks_empty(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


def test_get_tasks(client):
    task1 = {"title": "Task 1", "description": "First task"}
    task2 = {"title": "Task 2", "description": "Second task"}
    client.post("/tasks", json=task1)
    client.post("/tasks", json=task2)
    
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Task 1"
    assert data[1]["title"] == "Task 2"


def test_get_task_by_id(client):
    task_data = {"title": "Test Task", "description": "Test description"}
    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]
    
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == task_data["title"]


def test_get_task_not_found(client):
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"]


def test_update_task(client):
    task_data = {"title": "Original Title", "completed": False}
    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]
    update_data = {"title": "Updated Title", "completed": True}
    response = client.put(f"/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["completed"] is True


def test_update_task_partial(client):
    task_data = {"title": "Original Title", "description": "Original", "completed": False}
    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]
    update_data = {"completed": True}
    response = client.put(f"/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Original Title"
    assert data["completed"] is True


def test_update_task_not_found(client):
    update_data = {"title": "Updated"}
    response = client.put("/tasks/999", json=update_data)
    assert response.status_code == 404


def test_delete_task(client):
    task_data = {"title": "Task to Delete"}
    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204
    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404


def test_delete_task_not_found(client):
    response = client.delete("/tasks/999")
    assert response.status_code == 404


def test_task_pagination(client):
    for i in range(5):
        client.post("/tasks", json={"title": f"Task {i}"})

    response = client.get("/tasks?skip=0&limit=3")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 3

    response = client.get("/tasks?skip=3&limit=3")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_task_pagination_invalid(client):
    response = client.get("/tasks?skip=-1")
    assert response.status_code == 422
    
    response = client.get("/tasks?limit=101")
    assert response.status_code == 422
    
    response = client.get("/tasks?limit=0")
    assert response.status_code == 422


def test_task_title_validation(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422
    long_title = "x" * 256
    response = client.post("/tasks", json={"title": long_title})
    assert response.status_code == 422

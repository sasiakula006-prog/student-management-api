from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_post_create(admin_token):
    response = client.post(
    "/students",
    json={
        "name": "bavanish",
        "age": 20,
        "department": "metallurgy",
        "email": "mm24b027@smail.iitm.ac.in"
        },
        headers=admin_token

    )
    data = response.json()
    assert response.status_code == 201
    assert data["name"] == 'bavanish'
    assert data['age'] == 20

def test_post_create2(student_token):
    response = client.post(
    "/students",
    json={
        "name": "klRahul",
        "age": -1,
        "department": "CSE",
        "email": "klrahul@gmail.com"
        }, 
        headers=student_token

    )
    assert response.status_code == 403

def test_get():
    token = "jEWBFJfqwefqwfqasfFM212jd"
    response = client.get('/students/1', headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401

def test_get1(admin_token):
    response = client.get('/students', headers=admin_token)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_put(admin_token,student):
    response = client.put(f'/students/{student.id}',
    json={
        "name": "KLRahul",
        "age": 22,
        "department": "CSE",
        "email": "klrahul@gmail.com"
        }, headers=admin_token)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "KLRahul"


def test_patch(admin_token):
    response = client.patch('/students/9',
    json={
        "age" : 20
    }, headers=admin_token)
    assert response.status_code == 404


def test_delete(admin_token,student):
    response = client.delete(f'/students/{student.id}',headers=admin_token)
    assert response.status_code == 200
    response = client.get(
        f"/students/{student.id}",
        headers=admin_token
    )
    assert response.status_code == 404


def test_register():
    response = client.post('/auth/register',
    json={"email": "newuser@example.com",
    "password": "testpassword123"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "newuser@example.com"
    assert "hashed_password" not in data

    response_2 = client.post('/auth/register',
        json={"email": "newuser@example.com",
        "password": "testpassword123"
        })
    assert response_2.status_code == 409

def test_login(student_token):
    response = client.post('/auth/login',
        data={
            "username" : "student_test@example.com",
            "password" : "testpassword"})
    d = response.json()
    assert response.status_code == 200
    assert "access_token" in d
    assert "refresh_token" in d
    assert d["token_type"] == "bearer"

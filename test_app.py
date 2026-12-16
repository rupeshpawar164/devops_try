# 1. Install Flask and Pytest using pip.
# 2. Create Flask APIs using GET and POST methods.
# 3. Create a separate test file named test_app.py.
# 4. Import Flask application into the test file.
# 5. Use @pytest.fixture to create a reusable test client.
# 6. Use client.get() and client.post() to test APIs.
# 7. Use assert to validate API responses.
# 8. Execute test cases using pytest -v.


import pytest
from app import app, students


@pytest.fixture
def client():

    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_get_students(client):

    response = client.get("/students")

    assert response.status_code == 200
    assert len(response.json) >= 2


def test_get_student(client):

    response = client.get("/students/1")

    assert response.status_code == 200
    assert response.json["name"] == "Rupesh"


def test_student_not_found(client):

    response = client.get("/students/100")

    assert response.status_code == 404


def test_add_student(client):

    response = client.post(
        "/students",
        json={"name": "Rahul"}
    )

    assert response.status_code == 201
    assert response.json["name"] == "Rahul"




─ .github/
    └── workflows/
        └── python-ci.yml
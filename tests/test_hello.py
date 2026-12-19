# from fastapi.testclient import TestClient

# from app.main import app

# client = TestClient(app)

# def test_version():
#     response = client.get("/version")
#     assert response.status_code == 200
#     assert response.json()["version"] == "0.1.0"

# def test_hello_default_greeting():
#     response = client.get("/hello/asha")
#     assert response.json() == {"message":"Hello, Asha!"}

# def test_hello_custom_greeting():
#     response = client.get("/hello/asha", params={"greeting":"Hi"})
#     assert response.json() == {"message":"Hi, Asha!"}

# def test_page_size_is_limited():
#     response = client.get("/page-size", params={"size":500})
#     assert response.json() == {"requested":500,"used":100}

# def test_page_size_invalid_value():
#     response = client.get("/page-size", params={"size":"xyz"})
#     assert response.status_code == 422
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_health_answers_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "orders"}

def test_unknown_path_is_404():
    response = client.get("/does-not-exist")
    assert response.status_code == 404

def test_version_answers_crct():
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {"version": "0.1.0"}

def test_list_products_answers_crct():
    response = client.get("/products")
    assert response.status_code == 200
    products = response.json()
    assert isinstance(products, list)
    assert len(products) == 13

def test_get_product_answers_crct():
    response = client.get("/products/1")
    assert response.status_code == 200
    product = response.json()
    assert isinstance(product, dict)
    assert product["id"] == 1

def test_get_404_product_crct():
    response = client.get("/products/99")
    assert response.status_code == 404
    

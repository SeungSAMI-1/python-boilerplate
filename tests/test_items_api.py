from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from api.main import app
from batch.main import app as batch_app
from domain.db.base import Base
from domain.db.session import get_db


TEST_DATABASE_URL = "sqlite://"
engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db() -> Generator[Session, None, None]:
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def setup_database() -> Generator[None, None, None]:
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = override_get_db
    batch_app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.clear()
    batch_app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture
def batch_client() -> TestClient:
    return TestClient(batch_app)


def test_health_check(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_api_sample_ping(client: TestClient) -> None:
    response = client.get("/api/v1/samples/ping")

    assert response.status_code == 200
    assert response.json() == {"message": "api sample ok"}


def test_item_crud_flow(client: TestClient) -> None:
    create_response = client.post(
        "/api/v1/items",
        json={"name": "sample item", "description": "sample description"},
    )

    assert create_response.status_code == 201
    created_item = create_response.json()
    assert created_item["name"] == "sample item"
    assert created_item["description"] == "sample description"

    list_response = client.get("/api/v1/items")

    assert list_response.status_code == 200
    assert list_response.json()["total"] == 1
    assert len(list_response.json()["items"]) == 1

    item_id = created_item["id"]

    read_response = client.get(f"/api/v1/items/{item_id}")

    assert read_response.status_code == 200
    assert read_response.json()["id"] == item_id

    update_response = client.put(
        f"/api/v1/items/{item_id}",
        json={"name": "updated item", "description": "updated description"},
    )

    assert update_response.status_code == 200
    assert update_response.json()["name"] == "updated item"

    delete_response = client.delete(f"/api/v1/items/{item_id}")

    assert delete_response.status_code == 204

    missing_response = client.get(f"/api/v1/items/{item_id}")

    assert missing_response.status_code == 404


def test_sample_batch_run(client: TestClient) -> None:
    client.post(
        "/api/v1/items",
        json={"name": "batch item", "description": "for batch"},
    )

    response = client.post("/api/v1/batches/sample/run")

    assert response.status_code == 200
    assert response.json() == {
        "job_name": "sample_batch",
        "status": "completed",
        "processed_count": 1,
    }


def test_batch_app_sample_run(batch_client: TestClient) -> None:
    create_response = batch_client.post(
        "/batch/v1/jobs/sample/run",
    )

    assert create_response.status_code == 200
    assert create_response.json() == {
        "job_name": "sample_batch",
        "status": "completed",
        "processed_count": 0,
    }

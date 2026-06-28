"""Tests for API endpoints"""

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class TestHealthEndpoints:
    """Test health check endpoints"""

    def test_root(self):
        response = client.get("/")
        assert response.status_code == 200
        assert "name" in response.json()
        assert "version" in response.json()

    def test_health(self):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


class TestAuthEndpoints:
    """Test authentication endpoints"""

    def test_register(self):
        response = client.post(
            "/api/auth/register",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "testpass123"
            }
        )
        assert response.status_code in [201, 400]  # Success or username exists

    def test_login(self):
        response = client.post(
            "/api/auth/login",
            data={
                "username": "testuser",
                "password": "testpass123"
            }
        )
        assert response.status_code in [200, 401]


class TestBooksEndpoints:
    """Test book endpoints"""

    def test_create_book(self):
        response = client.post(
            "/api/books",
            json={
                "title": "测试书籍",
                "author": "测试作者"
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "测试书籍"

    def test_list_books(self):
        response = client.get("/api/books")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert "page" in data

    def test_get_book_not_found(self):
        response = client.get("/api/books/99999")
        assert response.status_code == 404


class TestLearningEndpoints:
    """Test learning endpoints"""

    def test_get_learning_path(self):
        response = client.get("/api/learning/path/1")
        assert response.status_code == 200

    def test_get_today_learning(self):
        response = client.get("/api/learning/today")
        assert response.status_code == 200

    def test_get_learning_stats(self):
        response = client.get("/api/learning/stats")
        assert response.status_code == 200


class TestTopicsEndpoints:
    """Test hot topics endpoints"""

    def test_get_hot_topics(self):
        response = client.get("/api/topics/hot")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data


class TestSelectionEndpoints:
    """Test selection endpoints"""

    def test_list_selections(self):
        response = client.get("/api/selection")
        assert response.status_code == 200

    def test_create_selection(self):
        response = client.post(
            "/api/selection/create",
            json={
                "title": "测试选题",
                "type": "article",
                "source": "manual"
            }
        )
        assert response.status_code == 200


class TestContentEndpoints:
    """Test content endpoints"""

    def test_create_article(self):
        response = client.post(
            "/api/content/article",
            json={
                "topic_id": 1,
                "outline": ["章节1", "章节2"],
                "style": "technical"
            }
        )
        assert response.status_code == 200


class TestDistributeEndpoints:
    """Test distribution endpoints"""

    def test_distribute(self):
        response = client.post(
            "/api/distribute/article/1",
            json={
                "platforms": ["wechat"],
                "schedule_time": None
            }
        )
        assert response.status_code == 200


class TestFeedbackEndpoints:
    """Test feedback endpoints"""

    def test_get_analytics(self):
        response = client.get("/api/feedback/analytics")
        assert response.status_code == 200

    def test_get_learning_feedback(self):
        response = client.get("/api/feedback/learning")
        assert response.status_code == 200


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

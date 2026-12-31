import pytest

class TestPostsAPI:

    def test_get_single_post(self, api_client, base_url):
        response = api_client.get(
            f"{base_url}/posts/1",
            timeout=10
        )

        assert response.status_code == 200

        data = response.json()

        assert data["id"] == 1
        assert data["userId"] == 1
        assert isinstance(data["title"], str)
        assert len(data["title"]) > 0

    @pytest.mark.parametrize("post_id", [1, 2, 3, 5, 10])
    def test_get_multiple_posts(
        self, api_client, base_url, post_id
    ):   
        response = api_client.get(
            f"{base_url}/posts/{post_id}",
            timeout=10
        )

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == post_id

    def test_get_nonexistent_post(self, api_client, base_url):
        response = api_client.get(
            f"{base_url}/posts/999999",
            timeout=10
        )       
        assert response.status_code == 404

    def test_create_post(self, api_client, base_url):
        payload = {
            "title": "QA Automation Portfolio by Jonel",
            "body": "My first API automation project",
            "userId": 1
        }     

        response = api_client.post(
            f"{base_url}/posts",
            json=payload,
            timeout=10
        )

        assert response.status_code == 201

        data = response.json()

        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["userId"] == payload["userId"]
        assert "id" in data

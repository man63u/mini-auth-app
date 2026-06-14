from src.auth import login


def test_login_success():
    result = login("alice", "password123")
    assert result["ok"] is True
    assert "token" in result


def test_login_wrong_password():
    result = login("alice", "wrong")
    assert result["ok"] is False
    assert result["error"] == "invalid credentials"
import jwt
import pytest
from fastapi import HTTPException

from core.routers.auth import login_for_access_token
from core.security_config import JWT_SECRET


@pytest.mark.asyncio
async def test_terminal_token_endpoint_is_disabled_outside_development(monkeypatch):
    monkeypatch.setenv("ENVIRONMENT", "production")

    with pytest.raises(HTTPException) as error:
        await login_for_access_token()

    assert error.value.status_code == 404


@pytest.mark.asyncio
async def test_terminal_token_endpoint_issues_verifiable_development_token(monkeypatch):
    monkeypatch.setenv("ENVIRONMENT", "development")

    response = await login_for_access_token()
    payload = jwt.decode(response["access_token"], JWT_SECRET, algorithms=["HS256"])

    assert response["token_type"] == "bearer"
    assert payload["user_id"] == "default_user"

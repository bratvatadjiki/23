from app.core.config import settings


def psychologist_public_url(slug: str) -> str:
    return f"{settings.public_base_url}/public/psychologist/{slug}"


def public_test_url(token: str) -> str:
    return f"{settings.public_base_url}/public/t/{token}"

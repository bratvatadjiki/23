from datetime import datetime

from pydantic import BaseModel

from app.schemas.common import ORMModel


class DistributionLinkCreateRequest(BaseModel):
    title: str
    max_uses: int | None = None
    expires_at: datetime | None = None


class DistributionLinkUpdateRequest(BaseModel):
    title: str | None = None
    max_uses: int | None = None
    expires_at: datetime | None = None
    is_active: bool | None = None


from pydantic import BaseModel, ConfigDict

class DistributionLinkOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    psychologist_id: str
    test_id: str
    title: str
    token: str
    is_active: bool
    max_uses: int | None
    current_uses: int
    expires_at: datetime | None
    public_url: str | None = None

from sqlalchemy.orm import Session

from app.models.psychologist_profile import PsychologistProfile
from app.models.user import User
from app.utils.markdown import markdown_to_html


class PsychologistService:
    def __init__(self, db: Session):
        self.db = db

    def get_profile(self, user_id: str) -> PsychologistProfile:
        profile = self.db.query(PsychologistProfile).filter(PsychologistProfile.user_id == user_id).first()
        if not profile:
            raise ValueError("Profile not found")
        return profile

    def update_profile(self, user_id: str, avatar_url: str | None, bio_markdown: str) -> PsychologistProfile:
        profile = self.get_profile(user_id)
        profile.avatar_url = avatar_url
        profile.bio_markdown = bio_markdown
        profile.bio_html = markdown_to_html(bio_markdown)
        self.db.commit()
        self.db.refresh(profile)
        return profile

    def get_public_card(self, slug: str) -> tuple[User, PsychologistProfile]:
        profile = self.db.query(PsychologistProfile).filter(PsychologistProfile.public_slug == slug).first()
        if not profile:
            raise ValueError("Profile not found")
        user = self.db.get(User, profile.user_id)
        return user, profile

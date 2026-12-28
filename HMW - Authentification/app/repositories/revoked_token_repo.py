from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.revoked_token import RevokedToken


class RevokedTokenRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, jti: str) -> None:
        self.db.add(RevokedToken(jti=jti))
        self.db.commit()

    def is_revoked(self, jti: str) -> bool:
        query = select(RevokedToken).where(RevokedToken.jti == jti)
        return self.db.scalar(query) is not None
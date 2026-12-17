from dataclasses import dataclass

from ...core.auth.entity import AuthEntity

@dataclass
class AdminEntity(AuthEntity):
	id: int | None
	username: str | None
	email: str | None
	password: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None
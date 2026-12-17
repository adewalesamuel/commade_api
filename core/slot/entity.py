from dataclasses import dataclass

@dataclass
class SlotEntity:
	id: int | None
	date: str | None
	time: str | None
	is_available: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None
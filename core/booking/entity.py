from dataclasses import dataclass

from ...core.slot.entity import SlotEntity

@dataclass
class BookingEntity:
	id: int | None
	full_name: str | None
	email: str | None
	slot_id: int | None
	slot: SlotEntity | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None
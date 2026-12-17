from typing import Any

from ...schemas.slot import SlotSchema
from .abstraction import ISlotValidator
from .entity import SlotEntity

class SlotValidator(ISlotValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = SlotSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> SlotEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		slot = SlotEntity(
			id=None,
			date=data_to_dict.get('date', None),
			time=data_to_dict.get('time', None),
			is_available=data_to_dict.get('is_available', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return slot
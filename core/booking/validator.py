from typing import Any

from ...schemas.booking import BookingSchema
from .abstraction import IBookingValidator
from .entity import BookingEntity

class BookingValidator(IBookingValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = BookingSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> BookingEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		booking = BookingEntity(
			id=None,
			full_name=data_to_dict.get('full_name', None),
			email=data_to_dict.get('email', None),
			slot_id=data_to_dict.get('slot_id', None),
			slot=None,
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return booking
import dateutil
from datetime import datetime

from ...models.booking import Booking
from .abstraction import IBookingFactory
from .entity import BookingEntity

class BookingFactory(IBookingFactory):
	def __int__(self):
		pass

	def entity_to_model(self, booking: BookingEntity) -> Booking:
		return Booking(
			id=booking.id,
			full_name=booking.full_name,
			email=booking.email,
			slot_id=booking.slot_id,
			slot=booking.slot,
			created_at=self.parse_str_to_date(booking.created_at),
			updated_at=self.parse_str_to_date(booking.updated_at),
			deleted_at=self.parse_str_to_date(booking.deleted_at),
		)

	def model_to_entity(self, model: Booking) -> BookingEntity:
		return BookingEntity(
			id=model.id,
			full_name=model.full_name,
			email=model.email,
			slot_id=model.slot_id,
			slot=model.slot,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None
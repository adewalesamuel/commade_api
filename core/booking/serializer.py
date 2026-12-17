from typing import Any, List

from ...schemas.booking import BookingSchema
from .abstraction import IBookingFactory, IBookingSerializer
from .entity import BookingEntity

class BookingSerializer(IBookingSerializer):
	def __init__(self, factory: IBookingFactory):
		self.schema = BookingSchema
		self.factory = factory

	def serialize(self, booking: BookingEntity):
		model = self.factory.entity_to_model(booking)
		return self.schema().dump(model)

	def serialize_many(
		self, bookings: List[BookingEntity]
	) -> Any:
		model_list = map(
			lambda booking: self.factory.entity_to_model(booking),
			bookings
		)
		return self.schema(many=True).dump(list(model_list))
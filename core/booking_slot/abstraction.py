from abc import ABC, abstractmethod
from typing import Any, List

from ...core.booking.entity import BookingEntity
from ...models.booking import Booking

class IBookingSlotService(ABC):
	@abstractmethod
	def book_slot(
		self, 
		validated: BookingEntity
	) -> BookingEntity: ...
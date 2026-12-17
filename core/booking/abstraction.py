from abc import ABC, abstractmethod
from typing import Any, List

from ...models.booking import Booking
from .entity import BookingEntity

class IBookingFactory(ABC):
	@abstractmethod
	def entity_to_model(self, booking: BookingEntity) -> Booking: ...
	
	@abstractmethod
	def model_to_entity(self, model: Booking) -> BookingEntity: ...

	
class IBookingValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> BookingEntity: ...


class IBookingSerializer(ABC):
	@abstractmethod
	def serialize(self, booking: BookingEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, bookings: List[BookingEntity]
	) -> Any: ...

	
class IBookingRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[BookingEntity]: ...

	@abstractmethod
	def get_paginated(
		self, 
		page: int, 
		page_size: int,
		email: str | None
	) -> tuple[List[BookingEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> BookingEntity | None: ...
	
	@abstractmethod
	def get_by_slot_id(self, id: int) -> BookingEntity | None: ...
	
	@abstractmethod
	def save(self, booking: BookingEntity) -> BookingEntity: ...

	@abstractmethod
	def update(self, id: int, booking: BookingEntity) -> BookingEntity: ...

	@abstractmethod
	def delete(self, id: int) -> BookingEntity: ...


class IBookingService(ABC):
	@abstractmethod
	def get_all(self,) -> List[BookingEntity]: ...

	@abstractmethod
	def get_paginated(
		self, 
		page: int, 
		page_size: int, 
		email: str | None
	) -> tuple[List[BookingEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> BookingEntity: ...

	@abstractmethod
	def save(self, validated: BookingEntity) -> BookingEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: BookingEntity
	) -> BookingEntity: ...

	@abstractmethod
	def delete(self, id: int) -> BookingEntity: ...
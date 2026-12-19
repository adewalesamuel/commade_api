from abc import ABC, abstractmethod
from typing import Any, List

from ...models.slot import Slot
from .entity import SlotEntity

class ISlotFactory(ABC):
	@abstractmethod
	def entity_to_model(self, slot: SlotEntity) -> Slot: ...
	
	@abstractmethod
	def model_to_entity(self, model: Slot) -> SlotEntity: ...

	
class ISlotValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> SlotEntity: ...


class ISlotSerializer(ABC):
	@abstractmethod
	def serialize(self, slot: SlotEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, slots: List[SlotEntity]
	) -> Any: ...

	
class ISlotRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[SlotEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[SlotEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> SlotEntity | None: ...
	
	@abstractmethod
	def save(self, slot: SlotEntity) -> SlotEntity: ...

	@abstractmethod
	def update(self, id: int, slot: SlotEntity) -> SlotEntity: ...

	@abstractmethod
	def mark_as_unavailable(self, id: int) -> bool : ...

	@abstractmethod
	def delete(self, id: int) -> SlotEntity: ...


class ISlotService(ABC):
	@abstractmethod
	def get_all(self,) -> List[SlotEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[SlotEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> SlotEntity: ...

	@abstractmethod
	def save(self, validated: SlotEntity) -> SlotEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: SlotEntity
	) -> SlotEntity: ...

	@abstractmethod
	def delete(self, id: int) -> SlotEntity: ...
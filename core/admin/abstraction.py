from abc import ABC, abstractmethod
from typing import Any, List

from ...models.admin import Admin
from .entity import AdminEntity

class IAdminFactory(ABC):
	@abstractmethod
	def entity_to_model(self, admin: AdminEntity) -> Admin: ...
	
	@abstractmethod
	def model_to_entity(self, model: Admin) -> AdminEntity: ...

	
class IAdminValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> AdminEntity: ...


class IAdminSerializer(ABC):
	@abstractmethod
	def serialize(self, admin: AdminEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, admins: List[AdminEntity]
	) -> Any: ...

	
class IAdminRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[AdminEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AdminEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> AdminEntity | None: ...
	
	@abstractmethod
	def get_by_email(self, email: str) -> AdminEntity | None: ...
	
	@abstractmethod
	def save(self, admin: AdminEntity) -> AdminEntity: ...

	@abstractmethod
	def update(self, id: int, admin: AdminEntity) -> AdminEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AdminEntity: ...


class IAdminService(ABC):
	@abstractmethod
	def get_all(self,) -> List[AdminEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AdminEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> AdminEntity: ...

	@abstractmethod
	def save(self, validated: AdminEntity) -> AdminEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: AdminEntity
	) -> AdminEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AdminEntity: ...
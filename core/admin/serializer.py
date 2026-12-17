from typing import Any, List

from ...schemas.admin import AdminSchema
from .abstraction import IAdminFactory, IAdminSerializer
from .entity import AdminEntity

class AdminSerializer(IAdminSerializer):
	def __init__(self, factory: IAdminFactory):
		self.schema = AdminSchema
		self.factory = factory

	def serialize(self, admin: AdminEntity):
		model = self.factory.entity_to_model(admin)
		return self.schema().dump(model)

	def serialize_many(
		self, admins: List[AdminEntity]
	) -> Any:
		model_list = map(
			lambda admin: self.factory.entity_to_model(admin),
			admins
		)
		return self.schema(many=True).dump(list(model_list))
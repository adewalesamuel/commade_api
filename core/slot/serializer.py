from typing import Any, List

from ...schemas.slot import SlotSchema
from .abstraction import ISlotFactory, ISlotSerializer
from .entity import SlotEntity

class SlotSerializer(ISlotSerializer):
	def __init__(self, factory: ISlotFactory):
		self.schema = SlotSchema
		self.factory = factory

	def serialize(self, slot: SlotEntity):
		model = self.factory.entity_to_model(slot)
		return self.schema().dump(model)

	def serialize_many(
		self, slots: List[SlotEntity]
	) -> Any:
		model_list = map(
			lambda slot: self.factory.entity_to_model(slot),
			slots
		)
		return (
			self.schema(
				many=True, 
				exclude=[
					'created_at', 
					'updated_at'
				]
			)
			.dump(list(model_list))
		)
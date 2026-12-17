import dateutil
from datetime import datetime

from ...utils.string import parse_str_to_time
from ...models.slot import Slot
from .abstraction import ISlotFactory
from .entity import SlotEntity

class SlotFactory(ISlotFactory):
	def __int__(self):
		pass

	def entity_to_model(self, slot: SlotEntity) -> Slot:
		return Slot(
			id=slot.id,
			date=self.parse_str_to_date(slot.date),
			time=parse_str_to_time(slot.time),
			is_available=slot.is_available,
			created_at=self.parse_str_to_date(slot.created_at),
			updated_at=self.parse_str_to_date(slot.updated_at),
			deleted_at=self.parse_str_to_date(slot.deleted_at),
		)

	def model_to_entity(self, model: Slot) -> SlotEntity:
		return SlotEntity(
			id=model.id,
			date=model.date.__str__(),
			time=model.time.__str__(),
			is_available=model.is_available,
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
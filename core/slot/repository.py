from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ...utils.string import parse_str_to_date, parse_str_to_time
from ...models.slot import Slot
from .abstraction import ISlotFactory, ISlotRepository
from .entity import SlotEntity

class SlotRepository(ISlotRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: ISlotFactory
	):
		self.session = session
		self.factory = factory

	def get_all(self) -> List[SlotEntity]:
		models = (
			self.session.query(Slot)
			.filter(Slot.deleted_at.is_(None))
			.order_by(Slot.created_at.desc())
			.all()
		)
		slots = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(slots)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[SlotEntity], dict[str, Any]]:
		query = (
			self.session.query(Slot)
			.filter(Slot.deleted_at.is_(None))
		)
		total = query.count()
		models = (
			query.order_by(Slot.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		slots = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		slot_list = list(slots)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(slot_list[:]),
			'total': total,
		}

		return (
			slot_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> SlotEntity | None:
		model = (
			self.session.query(Slot)
			.filter(
				Slot.id == id,
				Slot.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		slot = self.factory.model_to_entity(model)
		return slot
	
	def save(self, slot: SlotEntity) -> SlotEntity:
		model = Slot()
		
		model.date = parse_str_to_date(slot.date) or model.date
		model.time = parse_str_to_time(slot.time) or model.time
		model.is_available = slot.is_available or True
		
		self.session.add(model)
		self.session.commit()

		slot = self.factory.model_to_entity(model)

		return slot

	def update(self, id: int, slot: SlotEntity) -> SlotEntity:
		model = (
			self.session.query(Slot)
			.filter(
				Slot.id == id,
				Slot.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return slot
		
		model.date = parse_str_to_date(slot.date) or model.date
		model.time = parse_str_to_time(slot.time) or model.time
		model.is_available = (
			slot.is_available 
			if slot.is_available is not None 
			else model.is_available
		)
		
		self.session.commit()

		slot = self.factory.model_to_entity(model)

		return slot

	def mark_as_unavailable(self, id: int) -> bool:
		model = (
			self.session.query(Slot)
			.filter(
				Slot.id == id,
				Slot.deleted_at.is_(None)
			)
			.first()
		)
		if model is None: return False
		model.is_available = False
		self.session.commit()

		return True

	def delete(self, id: int) -> SlotEntity:
		model = (
			self.session.query(Slot)
			.filter(
				Slot.id == id,
				Slot.deleted_at.is_(None)
			).first()
		)
		slot = self.factory.model_to_entity(model)

		if model is None: return slot

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return slot
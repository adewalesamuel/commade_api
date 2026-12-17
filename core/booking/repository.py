from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ...models.booking import Booking
from .abstraction import IBookingFactory, IBookingRepository
from .entity import BookingEntity

class BookingRepository(IBookingRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IBookingFactory
	):
		self.session = session
		self.factory = factory

	def get_all(self) -> List[BookingEntity]:
		models = (
			self.session.query(Booking)
			.join(Booking.slot)
			.filter(Booking.deleted_at.is_(None))
			.order_by(Booking.created_at.desc())
			.all()
		)
		bookings = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(bookings)

	def get_paginated(
		self, 
		page: int, 
		page_size: int, 
		email: str | None
	) -> tuple[List[BookingEntity], dict[str, Any]]:
		query = (
			self.session.query(Booking)
			.join(Booking.slot)
			.filter(Booking.deleted_at.is_(None))
		)

		if email is not None: 
			query = query.filter(Booking.email == email)

		total = query.count()
		models = (
			query.order_by(Booking.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		bookings = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		booking_list = list(bookings)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(booking_list[:]),
			'total': total,
		}

		return (
			booking_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> BookingEntity | None:
		model = (
			self.session.query(Booking)
			.join(Booking.slot)
			.filter(
				Booking.id == id,
				Booking.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		booking = self.factory.model_to_entity(model)
		return booking
	
	def get_by_slot_id(self, id: int) -> BookingEntity | None:
		model = (
			self.session.query(Booking)
			.join(Booking.slot)
			.filter(
				Booking.slot_id == id,
				Booking.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		booking = self.factory.model_to_entity(model)
		return booking
	
	def save(self, booking: BookingEntity) -> BookingEntity:
		model = Booking()
		
		model.full_name = booking.full_name or model.full_name
		model.email = booking.email or model.email
		model.slot_id = booking.slot_id or model.slot_id
		
		self.session.add(model)
		self.session.commit()

		booking = self.factory.model_to_entity(model)

		return booking

	def update(self, id: int, booking: BookingEntity) -> BookingEntity:
		model = (
			self.session.query(Booking)
			.filter(
				Booking.id == id,
				Booking.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return booking
		
		model.full_name = booking.full_name or model.full_name
		model.email = booking.email or model.email
		model.slot_id = booking.slot_id or model.slot_id
		
		self.session.commit()

		booking = self.factory.model_to_entity(model)

		return booking

	def delete(self, id: int) -> BookingEntity:
		model = (
			self.session.query(Booking)
			.filter(
				Booking.id == id,
				Booking.deleted_at.is_(None)
			).first()
		)
		booking = self.factory.model_to_entity(model)

		if model is None: return booking

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return booking
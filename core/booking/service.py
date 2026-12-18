from werkzeug.exceptions import NotFound, Conflict

from .abstraction import IBookingRepository, IBookingService
from .entity import BookingEntity


class BookingService(IBookingService):
	def __init__(
			self, 
			repository: IBookingRepository,
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(
			self, 
			page: int, 
			page_size: int,
			email: str | None
		):
		return (
			self.repository.get_paginated(
				page, page_size, email
			)
		)
		
	def find_by_id(self, id: int):
		booking = self.repository.get_by_id(id)
		if booking is None: raise NotFound('réservation non trouvée')
		return booking
		
	def save(self, validated: BookingEntity):
		is_slot_taken = self.repository.get_by_slot_id(
			validated.slot_id or False
		)
		if (is_slot_taken): 
			raise Conflict(
				"Ce créneau n'est pas disponible. " +
				"Veuillez en choisir un autre"
			)
		return self.repository.save(validated)

	def update(
		self, id: int, validated: BookingEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, booking=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)
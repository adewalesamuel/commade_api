from werkzeug.exceptions import NotFound, Conflict

from ...core.booking.abstraction import IBookingRepository
from ...core.booking.entity import BookingEntity
from ...core.slot.abstraction import ISlotRepository
from .abstraction import IBookingSlotService


class BookingSlotService(IBookingSlotService):
	def __init__(
			self, 
			booking_repository: IBookingRepository,
			slot_repository: ISlotRepository,
	):
		self.booking_repository = booking_repository
		self.slot_repository = slot_repository
		
	def book_slot(self, validated: BookingEntity):
		is_slot_taken = self.booking_repository.get_by_slot_id(
			validated.slot_id or False
		)
		if (is_slot_taken or validated.slot_id is None): 
			raise Conflict(
				"Ce créneau n'est pas disponible. " +
				"Veuillez en choisir un autre"
			)

		booking = self.booking_repository.save(validated)
		self.slot_repository.mark_as_unavailable(validated.slot_id)

		return booking
from sqlalchemy.orm import relationship
from .db import mapper_registry
from .models.slot import Slot
from .models.booking import Booking

Slot.bookings = relationship('Booking', order_by = Booking.id, back_populates = 'slot')

mapper_registry.configure()
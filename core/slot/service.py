from werkzeug.exceptions import NotFound

from .abstraction import ISlotRepository, ISlotService
from .entity import SlotEntity


class SlotService(ISlotService):
	def __init__(
			self, 
			repository: ISlotRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		slot = self.repository.get_by_id(id)
		if slot is None: raise NotFound('crénaux non trouvé')
		return slot
		
	def save(self, validated: SlotEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: SlotEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, slot=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)
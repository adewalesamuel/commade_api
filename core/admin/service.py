from werkzeug.exceptions import NotFound

from .abstraction import IAdminRepository, IAdminService
from .entity import AdminEntity


class AdminService(IAdminService):
	def __init__(
			self, 
			repository: IAdminRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		admin = self.repository.get_by_id(id)
		if admin is None: raise NotFound('admin non trouvé')
		return admin
		
	def save(self, validated: AdminEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: AdminEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, admin=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)
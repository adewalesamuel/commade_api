import dateutil
from datetime import datetime

from ...models.admin import Admin
from .abstraction import IAdminFactory
from .entity import AdminEntity

class AdminFactory(IAdminFactory):
	def __int__(self):
		pass

	def entity_to_model(self, admin: AdminEntity) -> Admin:
		return Admin(
			id=admin.id,
			username=admin.username,
			email=admin.email,
			password=admin.password,
			created_at=self.parse_str_to_date(admin.created_at),
			updated_at=self.parse_str_to_date(admin.updated_at),
			deleted_at=self.parse_str_to_date(admin.deleted_at),
		)

	def model_to_entity(self, model: Admin) -> AdminEntity:
		return AdminEntity(
			id=model.id,
			username=model.username,
			email=model.email,
			password=model.password,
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
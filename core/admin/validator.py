from typing import Any

from ...schemas.admin import AdminSchema
from .abstraction import IAdminValidator
from .entity import AdminEntity

class AdminValidator(IAdminValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = AdminSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> AdminEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		admin = AdminEntity(
			id=None,
			username=data_to_dict.get('username', None),
			email=data_to_dict.get('email', None),
			password=data_to_dict.get('password', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return admin
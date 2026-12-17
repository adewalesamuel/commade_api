from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ...models.admin import Admin
from .abstraction import IAdminFactory, IAdminRepository
from .entity import AdminEntity

class AdminRepository(IAdminRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IAdminFactory
	):
		self.session = session
		self.factory = factory

	def get_all(self) -> List[AdminEntity]:
		models = (
			self.session.query(Admin)
			.filter(Admin.deleted_at.is_(None))
			.order_by(Admin.created_at.desc())
			.all()
		)
		admins = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(admins)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AdminEntity], dict[str, Any]]:
		query = (
			self.session.query(Admin)
			.filter(Admin.deleted_at.is_(None))
		)
		total = query.count()
		models = (
			query.order_by(Admin.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		admins = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		admin_list = list(admins)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(admin_list[:]),
			'total': total,
		}

		return (
			admin_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> AdminEntity | None:
		model = (
			self.session.query(Admin)
			.filter(
				Admin.id == id,
				Admin.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		admin = self.factory.model_to_entity(model)
		return admin
	
	def get_by_email(self, email: str) -> AdminEntity | None:
		model = (
			self.session.query(Admin)
			.filter(
				Admin.email == email,
				Admin.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		admin = self.factory.model_to_entity(model)
		return admin
	
	def save(self, admin: AdminEntity) -> AdminEntity:
		model = Admin()
		
		model.username = admin.username or model.username
		model.email = admin.email or model.email
		model.password = admin.password or model.password
		
		self.session.add(model)
		self.session.commit()

		admin = self.factory.model_to_entity(model)

		return admin

	def update(self, id: int, admin: AdminEntity) -> AdminEntity:
		model = (
			self.session.query(Admin)
			.filter(
				Admin.id == id,
				Admin.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return admin
		
		model.username = admin.username or model.username
		model.email = admin.email or model.email
		model.password = admin.password or model.password
		
		self.session.commit()

		admin = self.factory.model_to_entity(model)

		return admin

	def delete(self, id: int) -> AdminEntity:
		model = (
			self.session.query(Admin)
			.filter(
				Admin.id == id,
				Admin.deleted_at.is_(None)
			).first()
		)
		admin = self.factory.model_to_entity(model)

		if model is None: return admin

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return admin
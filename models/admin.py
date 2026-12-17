from datetime import datetime, date, time
	
from sqlalchemy import (
	Integer, BigInteger, String, Text, 
	Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ..db import Base

class Admin(Base):
	__tablename__ = 'admins'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	username: Mapped[str] = mapped_column(String(225), unique = True, nullable = False)
	email: Mapped[str] = mapped_column(String(225), unique = True, nullable = False)
	password: Mapped[str] = mapped_column(String(225), nullable = False)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)
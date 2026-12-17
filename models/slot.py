from datetime import datetime, date, time
	
from sqlalchemy import (
	Integer, BigInteger, String, Text, 
	Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ..db import Base

class Slot(Base):
	__tablename__ = 'slots'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	date: Mapped[date] = mapped_column(Date, nullable = False)
	time: Mapped[time] = mapped_column(Time, nullable = False)
	is_available: Mapped[bool] = mapped_column(Boolean, nullable = False, default = True)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)
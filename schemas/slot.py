from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.slot import Slot

class SlotSchema(SQLAlchemySchema):
	class Meta:
		model = Slot
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	date = auto_field(
		error_messages={
			"required": "date est requis.",
			"null": "date ne doit pas être null.",
			"validator_failed": "echec de la validation.",
		}
	)
	time = auto_field(
		error_messages={
			"required": "time est requis.",
			"null": "time ne doit pas être null.",
			"validator_failed": "echec de la validation.",
		}
	)
	is_available = auto_field(
		error_messages={
			"required": "is_available est requis.",
			"null": "is_available ne doit pas être null.",
			"validator_failed": "echec de la validation.",
			"invalid": "is_available doit être oui ou non",
		}
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)

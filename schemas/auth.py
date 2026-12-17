from marshmallow import (
    validates_schema, 
    Schema,
    fields,
    validate, 
    ValidationError,
    EXCLUDE
)

class RegisterSchema(Schema):        
    class Meta:
        unknown = EXCLUDE

    first_name = fields.Str(
        validate=validate.Length(max=225),
        error_messages={
            "invalid": "first_name est un string invalide.",
        }
    )
    last_name = fields.Str(
        validate=validate.Length(max=225),
        error_messages={
            "invalid": "first_name est un string invalide.",
        }
    )
    email = fields.Email(
        validate=[
            validate.Email(error="email n'est pas valide"), 
            validate.Length(max=225)
        ], 
        required=True,
        error_messages={
            "required": "email est requis.",
            "null": "email ne doit pas être null.",
            "invalid": "email est un email invalide.",
            "validator_failed": "echec de la validation.",
        }
    )
    password = fields.Str(
        validate=validate.Length(min=6, max=225), 
        required=True,
        error_messages={
            "required": "password est requis.",
            "null": "password ne doit pas être null.",
            "invalid": "password est un string invalide.",
            "validator_failed": "echec de la validation.",
        }
    )

class LoginSchema(Schema):        
    class Meta:
        unknown = EXCLUDE

    email = fields.Email(
        validate=[
            validate.Email(error="email n'est pas valide"), 
            validate.Length(max=225)
        ], 
        required=True,
        error_messages={
            "required": "email est requis.",
            "null": "email ne doit pas être null.",
            "invalid": "email est un email invalide.",
            "validator_failed": "echec de la validation.",
        }
    )
    password = fields.Str(
        validate=validate.Length(
            min=6, 
            max=225,
            error="password doit au moins avoir 6 charactères"
        ), 
        required=True,
        error_messages={
            "required": "password est requis.",
            "null": "password ne doit pas être null.",
            "invalid": "password est une string invalide.",
            "validator_failed": "echec de la validation.",
        }
    )

class ForgotPasswordSchema(Schema):
    class Meta:
        unknown = EXCLUDE

    password = fields.Str(
        validate=[
            validate.Length(
                min=6, 
                max=225,
                error="password doit au moins avoir 6 charactères"
            ),
        ], 
        required=True,
        error_messages={
            "required": "password est requis.",
            "null": "password ne doit pas être null.",
            "invalid": "password est une string invalide.",
            "validator_failed": "echec de la validation.",
        }
    )
    password_confirmation = fields.Str(
        validate=[
            validate.Length(
                min=6, 
                max=225,
                error="password_confirmation doit au moins avoir 6 charactères"
            ),
            validate.Equal(
                password,
                error="password_confirmation n'est pas correct"
            )
        ], 
        required=True,
                error_messages={
            "required": "password_confirmation est requis.",
            "null": "password_confirmation ne doit pas être null.",
            "invalid": "password_confirmation est une string invalide.",
            "validator_failed": "echec de la validation.",
        }
    )

class ResetPasswordSchema(Schema):
    class Meta:
        unknown = EXCLUDE

    password = fields.Str(
        validate=[
            validate.Length(
                min=6, 
                max=225,
                error="password doit au moins avoir 6 charactères"
            ),
        ], 
        required=True,
        error_messages={
            "required": "password est requis.",
            "null": "password ne doit pas être null.",
            "invalid": "password est une string invalide.",
            "validator_failed": "echec de la validation.",
        }
    )
    password_confirmation = fields.Str(
        validate=[
            validate.Length(
                min=6, 
                max=225,
                error="password_confirmation doit au moins avoir 6 charactères"
            ),
            validate.Equal(
                password,
                error="password_confirmation n'est pas correct"
            )
        ], 
        required=True,
        error_messages={
            "required": "password_confirmation est requis.",
            "null": "password_confirmation ne doit pas être null.",
            "invalid": "password_confirmation est une string invalide.",
            "validator_failed": "echec de la validation.",
        }
    )
    token = fields.Str(
        validate=validate.Length(min=6, max=225), 
        required=True,
        error_messages={
            "required": "token est requis.",
            "null": "token ne doit pas être null.",
            "invalid": "token est une string invalide.",
            "validator_failed": "echec de la validation.",
        }
    )
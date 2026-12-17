from typing import Any

from .entity import (

    LoginEntity, 
    ForgotPasswordEntity, 
    ResetPasswordEntity,
)
from ...schemas.auth import (
    LoginSchema, 
    ResetPasswordSchema,
)
from .abstraction import (
    ILoginValidator, 
    IForgotPasswordValidator, 
    IResetPasswordValidator
)

class LoginValidator(ILoginValidator):
    def __init__(self):
        self.schema = LoginSchema

    def validate(
        self, data: Any, partial: bool = False
    ):
        data_to_dict = dict(data)
        self.schema().load(data=data)
        login = LoginEntity(
            email=data_to_dict.get('email', None),
            password=data_to_dict.get('password', None),
        )

        return login

class ForgotPasswordValidator(IForgotPasswordValidator):
    def __init__(self):
        self.schema = ResetPasswordSchema

    def validate(
        self, data: Any, partial: bool = False
    ):
        data_to_dict = dict(data)
        self.schema().load(data=data)
        forgot_password = ForgotPasswordEntity(
            password=data_to_dict.get('password', None),
            password_confirmation=data_to_dict.get('password_confirmation', None),
        )

        return forgot_password

class PasswordUpdateValidator(IResetPasswordValidator):
    def __init__(self):
        self.schema = ResetPasswordSchema

    def validate(
        self, data: Any, partial: bool = False
    ):
        data_to_dict = dict(data)
        self.schema().load(data=data)
        reset_password = ResetPasswordEntity(
            token=data_to_dict.get('token', None),
            password=data_to_dict.get('password', None),
            password_confirmation=data_to_dict.get('password_confirmation', None),
        )

        return reset_password
from abc import ABC, abstractmethod
from typing import Any

from .entity import (
    AuthEntity,
    LoginEntity, 
    ForgotPasswordEntity, 
    ResetPasswordEntity
)


class ILoginValidator(ABC):
    @abstractmethod
    def validate(self, data: Any) -> LoginEntity: ...


class IForgotPasswordValidator(ABC):
    @abstractmethod
    def validate(self, data: Any) -> ForgotPasswordEntity: ...


class IResetPasswordValidator(ABC):
    @abstractmethod
    def validate(self, data: Any) -> ResetPasswordEntity: ...


class IAuthService(ABC):
    @abstractmethod
    def login(self, validated: LoginEntity) -> tuple[AuthEntity, str]: ...

    @abstractmethod
    def logout(self, auth: AuthEntity) -> bool: ...

    def forgot_password(self, validated: ForgotPasswordEntity) -> tuple[AuthEntity, str]: ...

    def reset_password(self, validated: ResetPasswordEntity) -> bool: ...
    
    def admin_login(self, validated: LoginEntity) -> tuple[AuthEntity, str]: ...
    
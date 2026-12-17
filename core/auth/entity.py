from dataclasses import dataclass

@dataclass
class AuthEntity:
    id: int | None
    username: str | None
    email: str | None
    password: str | None

@dataclass
class LoginEntity:
    email: str | None
    password: str | None

@dataclass
class ForgotPasswordEntity:
    password: str | None
    password_confirmation: str | None

@dataclass
class ResetPasswordEntity(ForgotPasswordEntity):
    token: str | None


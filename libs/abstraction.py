from abc import ABC, abstractmethod
from ..core.auth.entity import AuthEntity

class IStatelessSessionManager(ABC):
    @abstractmethod
    def create_token(self, auth: AuthEntity) -> str: ...
                     
    @abstractmethod
    def decode_token(self, token: str | None) -> AuthEntity | None: ...
    
    @abstractmethod
    def is_token_valid(self, token: str) -> bool: ...
                       
    @abstractmethod
    def revoke_token(self, auth: AuthEntity) -> bool: ...


class ICryptography(ABC):
    @abstractmethod
    def encrypt(self, message: str) -> str: ...
                     
    @abstractmethod
    def is_matching(self, source: str, target: str) -> bool: ...

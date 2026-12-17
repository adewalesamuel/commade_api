from datetime import datetime, timezone, timedelta
import jwt

from .. import config
from ..core.auth.entity import AuthEntity
from .abstraction import IStatelessSessionManager

exceptions = jwt.exceptions

class JwtSessionManager(IStatelessSessionManager):
    ALGORITHMS = ["HS256"]
    SECRET_KEY = str(config.jwt.get('SECRET_KEY'))

    def __init__(self, entity_type: str = 'user'):
        self.entity_type = entity_type

    def create_token(self, auth: AuthEntity) -> str:
        return (
            jwt.encode(
                {
                    f'{self.entity_type}_id' : auth.id, 
                    'exp' : (
                        datetime.now(timezone.utc) + 
                        timedelta(
                            config.jwt.get('EXPIRATION_DAYS', '')
                        )
                    )
                }, 
                key=self.SECRET_KEY,
                algorithm=self.ALGORITHMS[0]
            ) 
        )

    def is_token_valid(self, token: str | None) -> bool:
        if token is None: return False

        try:
            self.decode_token(token)
            return True
        except (
            exceptions.InvalidTokenError, 
            exceptions.DecodeError,
            exceptions.ExpiredSignatureError
        ):
            return False
    
    def decode_token(self, token: str | None) -> AuthEntity | None:
        if token is None: return None
        
        decoded = (
            jwt.decode(
                jwt=token, 
                key=self.SECRET_KEY, 
                algorithms=self.ALGORITHMS
            )
        )
        auth = AuthEntity(
            id=decoded.get(f'{self.entity_type}_id', None),
            username=None,
            email=None,
            password=None
        )

        return auth

    def revoke_token(self, auth: AuthEntity) -> bool:
        return True
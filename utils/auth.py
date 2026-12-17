from typing import Annotated
from fastapi import Header
from werkzeug.exceptions import Unauthorized, Forbidden


from ..core.auth.entity import AuthEntity
from ..utils import string
from ..libs.jwt import JwtSessionManager

def user_required(authorization: Annotated[str, Header()] = ''):
    session_manager = JwtSessionManager()
    token = string.get_bearer_token(authorization)

    if session_manager.is_token_valid(token) is False:
        raise Unauthorized('unauthorized')

    auth = session_manager.decode_token(token)
    if auth is None: raise Unauthorized('unauthorized')

    return auth


# def can(permission):
#     def wrapper(*args, **kwargs):
#         current_user: AuthEntity = args[0]
        
#         if (
#             current_user.role is None or
#             permission not in current_user.role.permissions
#             ):
#             raise Forbidden('access denied')
        
#     return wrapper
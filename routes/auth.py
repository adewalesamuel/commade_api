from typing import Annotated, Any
from fastapi import APIRouter, Body, Depends
from sqlalchemy.orm import Session, scoped_session

from .. import config
from ..db import get_session
from ..libs.jwt import JwtSessionManager
from ..libs.abstraction import ICryptography, IStatelessSessionManager
from ..libs.crypto import PasslibCrypto
from ..core.admin.entity import AdminEntity
from ..core.auth.validator import LoginValidator
from ..core.admin.repository import AdminRepository
from ..core.auth.abstraction import (
    ILoginValidator, 
    IAuthService,
)
from ..core.admin.abstraction import (
    IAdminFactory,
    IAdminSerializer
)
from ..core.auth.service import AuthService
from ..core.admin.serializer import AdminSerializer
from ..core.admin.factory import AdminFactory

ENDPOINT = ''
route = APIRouter(
    tags=["Auth"],
    prefix=str(config.app.get('API_PREFIX', ''))
)

def get_jwt_session_manager():
    return JwtSessionManager()

def get_passlib_crypto():
    return PasslibCrypto()

def get_admin_factory():
    return AdminFactory()

def get_login_validator():
    return LoginValidator()

def get_admin_serializer(
    admin_factory: Annotated[
        IAdminFactory, 
        Depends(get_admin_factory)
    ]
):
    return AdminSerializer(admin_factory)

def get_auth_service(
    session: Annotated[
        scoped_session[Session], 
        Depends(get_session)
    ],
    admin_factory: Annotated[
        IAdminFactory, 
        Depends(get_admin_factory)
    ],
    jwt_session_manager: Annotated[
        IStatelessSessionManager, 
        Depends(get_jwt_session_manager)
    ],
    passlib_crypto: Annotated[
        ICryptography, 
        Depends(get_passlib_crypto)
    ]
    
):
    return AuthService(
        AdminRepository(
            session=session,
            factory=admin_factory
        ),
        session_manager=jwt_session_manager,
        crypto=passlib_crypto
    )

@route.post(f'/login')
async def login(
    loginValidator: Annotated[
        ILoginValidator, 
        Depends(get_login_validator)
    ],
    admin_serializer: Annotated[
            IAdminSerializer, 
            Depends(get_admin_serializer)
        ],
    auth_service: Annotated[
        IAuthService,
        Depends(get_auth_service)
    ],
    body: Annotated[Any, Body()] = {},
):
    validated = loginValidator.validate(body)
    admin, token = auth_service.login(validated)
    data = admin_serializer.serialize(
        AdminEntity(
            id=admin.id,
            username=admin.username,
            email=admin.email,
            password=None,
            created_at=None,
            updated_at=None,
            deleted_at=None
        )
    )
    response = {
        'success': True,
        'data': data,
        'token': token
    }
        
    return response

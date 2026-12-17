from typing import Annotated, Any
from fastapi import APIRouter, Body, Depends
from sqlalchemy.orm import Session, scoped_session
from werkzeug.exceptions import Unauthorized

from .. import config
from ..db import get_session
#from ..api_docs import admin as api_doc
from ..constants import MAX_PAGE_SIZE
from ..utils.auth import user_required#, can
from ..core.auth.entity import AuthEntity
from ..core.admin.abstraction import (
    IAdminValidator, 
    IAdminService,
    IAdminFactory,
    IAdminSerializer
)
from ..core.admin.factory import AdminFactory
from ..core.admin.validator import AdminValidator
from ..core.admin.serializer import AdminSerializer
from ..core.admin.repository import AdminRepository
from ..core.admin.service import AdminService

ENDPOINT = '/admins'
route = APIRouter(
    tags=["Admin"],
    prefix=config.app.get('API_PREFIX', '')
)

def get_admin_factory():
    return AdminFactory()

def get_admin_validator(
    session: Annotated[
        scoped_session[Session], 
        Depends(get_session)
    ]
):
    return AdminValidator(session)

def get_admin_serializer(
    admin_factory: Annotated[
        IAdminFactory, 
        Depends(get_admin_factory)
    ]
):
    return AdminSerializer(admin_factory)

def get_admin_service(
    session: Annotated[
        scoped_session[Session], 
        Depends(get_session)
    ],
    admin_factory: Annotated[
        IAdminFactory, 
        Depends(get_admin_factory)
    ],
    
):
    return AdminService(
        AdminRepository(
            session=session,
            factory=admin_factory
        )
    )

@route.get(f'{ENDPOINT}')
def index(
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('index-(admin}'))],
    admin_serializer: Annotated[
        IAdminSerializer, 
        Depends(get_admin_serializer)
    ],
    admin_service: Annotated[
        IAdminService, 
        Depends(get_admin_service)
    ],
    page: int | None = None
):
    response = {'success': True}

    if (page is not None):
        admins, meta = admin_service.get_paginated(
            page=page, page_size=MAX_PAGE_SIZE
        )
        data = admin_serializer.serialize_many(admins)
        response = {
            **response, 
            **meta,
            'data': data
        }
    else:
        admins = admin_service.get_all()
        data = admin_serializer.serialize_many(admins)
        response = {
            **response, 
            'data': data
        }
        
    return response 


@route.post(f'{ENDPOINT}')
def store(
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(admin}'))],
    admin_validator: Annotated[
        IAdminValidator, 
        Depends(get_admin_validator)
    ],
    admin_serializer: Annotated[
        IAdminSerializer, 
        Depends(get_admin_serializer)
    ],
    admin_service: Annotated[
        IAdminService, 
        Depends(get_admin_service)
    ],
    body: Annotated[Any, Body()] = {},
):
    validated = admin_validator.validate(
        data=body, partial=False
    )
    admin = admin_service.save(validated)
    data = admin_serializer.serialize(admin)
    response = {
        'success': True,
        'data': data
    }

    return response



@route.get(f'{ENDPOINT}' + "/{id}")
def show(
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(admin}'))],
    id: int,
    admin_serializer: Annotated[
        IAdminSerializer, 
        Depends(get_admin_serializer)
    ],
    admin_service: Annotated[
        IAdminService, 
        Depends(get_admin_service)
    ],
): 
    admin = admin_service.find_by_id(id)
    data = admin_serializer.serialize(admin)
    response = {
        'success': True,
        'data': data
    }

    return response


@route.put(f'{ENDPOINT}' + "/{id}")
def update( 
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(admin}'))],
    id: int,
    admin_validator: Annotated[
        IAdminValidator, 
        Depends(get_admin_validator)
    ],
    admin_serializer: Annotated[
        IAdminSerializer, 
        Depends(get_admin_serializer)
    ],
    admin_service: Annotated[
        IAdminService, 
        Depends(get_admin_service)
    ],
    body: Annotated[Any, Body()] = {},
):
    validated = admin_validator.validate(
        data=body, partial=True
    )
    admin = admin_service.update(
        id=id, validated=validated
    )
    data = admin_serializer.serialize(admin)
    response = {
        'success': True,
        'data': data
    }

    return response

@route.delete(f'{ENDPOINT}/<int:id>')
def delete(
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(admin}'))],
    id: int,
    admin_serializer: Annotated[
        IAdminSerializer, 
        Depends(get_admin_serializer)
    ],
    admin_service: Annotated[
        IAdminService, 
        Depends(get_admin_service)
    ],
):
    admin = admin_service.delete(id)
    data = admin_serializer.serialize(admin)
    response = {
        'success': True,
        'data': data
    }

    return response
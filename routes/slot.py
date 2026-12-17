from typing import Annotated, Any
from fastapi import APIRouter, Body, Depends
from sqlalchemy.orm import Session, scoped_session
from werkzeug.exceptions import Unauthorized

from .. import config
from ..db import get_session
#from ..api_docs import slot as api_doc
from ..constants import MAX_PAGE_SIZE
from ..utils.auth import user_required#, can
from ..core.auth.entity import AuthEntity
from ..core.slot.abstraction import (
    ISlotValidator, 
    ISlotService,
    ISlotFactory,
    ISlotSerializer
)
from ..core.slot.factory import SlotFactory
from ..core.slot.validator import SlotValidator
from ..core.slot.serializer import SlotSerializer
from ..core.slot.repository import SlotRepository
from ..core.slot.service import SlotService

ENDPOINT = '/slots'
route = APIRouter(
    tags=["Slot"],
    prefix=config.app.get('API_PREFIX', '')
)

def get_slot_factory():
    return SlotFactory()

def get_slot_validator(
    session: Annotated[
        scoped_session[Session], 
        Depends(get_session)
    ]
):
    return SlotValidator(session)

def get_slot_serializer(
    slot_factory: Annotated[
        ISlotFactory, 
        Depends(get_slot_factory)
    ]
):
    return SlotSerializer(slot_factory)

def get_slot_service(
    session: Annotated[
        scoped_session[Session], 
        Depends(get_session)
    ],
    slot_factory: Annotated[
        ISlotFactory, 
        Depends(get_slot_factory)
    ],
    
):
    return SlotService(
        SlotRepository(
            session=session,
            factory=slot_factory
        )
    )

@route.get(f'{ENDPOINT}')
def index(
    slot_serializer: Annotated[
        ISlotSerializer, 
        Depends(get_slot_serializer)
    ],
    slot_service: Annotated[
        ISlotService, 
        Depends(get_slot_service)
    ],
    page: int | str | None
):
    response = {'success': True}
    page = None if page == '' else page

    if (page is not None):
        slots, meta = slot_service.get_paginated(
            page=int(page), page_size=MAX_PAGE_SIZE
        )
        data = slot_serializer.serialize_many(slots)
        response = {
            **response, 
            **meta,
            'data': data
        }
    else:
        slots = slot_service.get_all()
        data = slot_serializer.serialize_many(slots)
        response = {
            **response, 
            'data': data
        }
        
    return response 


@route.post(f'{ENDPOINT}')
def store(
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(slot}'))],
    slot_validator: Annotated[
        ISlotValidator, 
        Depends(get_slot_validator)
    ],
    slot_serializer: Annotated[
        ISlotSerializer, 
        Depends(get_slot_serializer)
    ],
    slot_service: Annotated[
        ISlotService, 
        Depends(get_slot_service)
    ],
    body: Annotated[Any, Body()] = {},
):
    validated = slot_validator.validate(
        data=body, partial=False
    )
    slot = slot_service.save(validated)
    data = slot_serializer.serialize(slot)
    response = {
        'success': True,
        'data': data
    }

    return response



@route.get(f'{ENDPOINT}' + "/{id}")
def show(
    id: int,
    slot_serializer: Annotated[
        ISlotSerializer, 
        Depends(get_slot_serializer)
    ],
    slot_service: Annotated[
        ISlotService, 
        Depends(get_slot_service)
    ],
): 
    slot = slot_service.find_by_id(id)
    data = slot_serializer.serialize(slot)
    response = {
        'success': True,
        'data': data
    }

    return response


@route.put(f'{ENDPOINT}' + "/{id}")
def update( 
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(slot}'))],
    id: int,
    slot_validator: Annotated[
        ISlotValidator, 
        Depends(get_slot_validator)
    ],
    slot_serializer: Annotated[
        ISlotSerializer, 
        Depends(get_slot_serializer)
    ],
    slot_service: Annotated[
        ISlotService, 
        Depends(get_slot_service)
    ],
    body: Annotated[Any, Body()] = {},
):
    validated = slot_validator.validate(
        data=body, partial=True
    )
    slot = slot_service.update(
        id=id, validated=validated
    )
    data = slot_serializer.serialize(slot)
    response = {
        'success': True,
        'data': data
    }

    return response

@route.delete(f'{ENDPOINT}/{{id}}')
def delete(
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(slot}'))],
    id: int,
    slot_serializer: Annotated[
        ISlotSerializer, 
        Depends(get_slot_serializer)
    ],
    slot_service: Annotated[
        ISlotService, 
        Depends(get_slot_service)
    ],
):
    slot = slot_service.delete(id)
    data = slot_serializer.serialize(slot)
    response = {
        'success': True,
        'data': data
    }

    return response
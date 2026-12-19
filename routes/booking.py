from typing import Annotated, Any
from fastapi import APIRouter, Body, Depends
from sqlalchemy.orm import Session, scoped_session
from werkzeug.exceptions import Unauthorized

from .. import config
from ..db import get_session
#from ..api_docs import booking as api_doc
from ..constants import MAX_PAGE_SIZE
from ..utils.auth import user_required#, can
from ..core.auth.entity import AuthEntity
from ..core.booking_slot.abstraction import IBookingSlotService
from ..core.booking.abstraction import (
    IBookingValidator, 
    IBookingService,
    IBookingFactory,
    IBookingSerializer
)
from ..core.booking.factory import BookingFactory
from ..core.booking.validator import BookingValidator
from ..core.booking.serializer import BookingSerializer
from ..core.booking.repository import BookingRepository
from ..core.booking.service import BookingService
from ..core.slot.repository import SlotRepository
from ..core.slot.factory import SlotFactory
from ..core.booking.factory import BookingFactory
from ..core.booking_slot.service import BookingSlotService

ENDPOINT = '/bookings'
route = APIRouter(
    tags=["Booking"],
    prefix=config.app.get('API_PREFIX', '')
)

def get_booking_factory():
    return BookingFactory()

def get_booking_validator(
    session: Annotated[
        scoped_session[Session], 
        Depends(get_session)
    ]
):
    return BookingValidator(session)

def get_booking_serializer(
    booking_factory: Annotated[
        IBookingFactory, 
        Depends(get_booking_factory)
    ]
):
    return BookingSerializer(booking_factory)

def get_booking_service(
    session: Annotated[
        scoped_session[Session], 
        Depends(get_session)
    ],
    booking_factory: Annotated[
        IBookingFactory, 
        Depends(get_booking_factory)
    ],
    
):
    return BookingService(
        BookingRepository(
            session=session,
            factory=booking_factory
        )
    )

def get_booking_slot_service(
    session: Annotated[
            scoped_session[Session], 
            Depends(get_session)
        ],
    booking_factory: Annotated[
        IBookingFactory, 
        Depends(get_booking_factory)
    ]
):
    return BookingSlotService(
        BookingRepository(
            session=session,
            factory=booking_factory
        ),
        SlotRepository(
            session=session,
            factory=SlotFactory()
        )
    )


@route.get(f'{ENDPOINT}')
def index(
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('index-(booking}'))],
    booking_serializer: Annotated[
        IBookingSerializer, 
        Depends(get_booking_serializer)
    ],
    booking_service: Annotated[
        IBookingService, 
        Depends(get_booking_service)
    ],
    page: int | None = None,
    email: str | None = None
):
    response = {'success': True}

    if (page is not None):
        bookings, meta = booking_service.get_paginated(
            page=page, 
            page_size=MAX_PAGE_SIZE,
            email=email
        )
        data = booking_serializer.serialize_many(bookings)
        response = {
            **response, 
            **meta,
            'data': data
        }
    else:
        bookings = booking_service.get_all()
        data = booking_serializer.serialize_many(bookings)
        response = {
            **response, 
            'data': data
        }
        
    return response 


@route.post(f'{ENDPOINT}')
def store(
    # auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(booking}'))],
    booking_validator: Annotated[
        IBookingValidator, 
        Depends(get_booking_validator)
    ],
    booking_serializer: Annotated[
        IBookingSerializer, 
        Depends(get_booking_serializer)
    ],
    booking_slot_service: Annotated[
        IBookingSlotService, 
        Depends(get_booking_slot_service)
    ],
    body: Annotated[Any, Body()] = {},
):
    validated = booking_validator.validate(
        data=body, partial=False
    )
    booking = booking_slot_service.book_slot(validated)
    data = booking_serializer.serialize(booking)
    response = {
        'success': True,
        'data': data
    }

    return response



@route.get(f'{ENDPOINT}/{{id}}')
def show(
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(booking}'))],
    id: int,
    booking_serializer: Annotated[
        IBookingSerializer, 
        Depends(get_booking_serializer)
    ],
    booking_service: Annotated[
        IBookingService, 
        Depends(get_booking_service)
    ],
): 
    booking = booking_service.find_by_id(id)
    data = booking_serializer.serialize(booking)
    response = {
        'success': True,
        'data': data
    }

    return response


@route.put(f'{ENDPOINT}/{{id}}')
def update( 
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(booking}'))],
    id: int,
    booking_validator: Annotated[
        IBookingValidator, 
        Depends(get_booking_validator)
    ],
    booking_serializer: Annotated[
        IBookingSerializer, 
        Depends(get_booking_serializer)
    ],
    booking_service: Annotated[
        IBookingService, 
        Depends(get_booking_service)
    ],
    body: Annotated[Any, Body()] = {},
):
    validated = booking_validator.validate(
        data=body, partial=True
    )
    booking = booking_service.update(
        id=id, validated=validated
    )
    data = booking_serializer.serialize(booking)
    response = {
        'success': True,
        'data': data
    }

    return response

@route.delete(f'{ENDPOINT}/{{id}}')
def delete(
    auth: Annotated[AuthEntity, Depends(user_required)],
    # has_permission: Annotated[bool, Depends(can('store-(booking}'))],
    id: int,
    booking_serializer: Annotated[
        IBookingSerializer, 
        Depends(get_booking_serializer)
    ],
    booking_service: Annotated[
        IBookingService, 
        Depends(get_booking_service)
    ],
):
    booking = booking_service.delete(id)
    data = booking_serializer.serialize(booking)
    response = {
        'success': True,
        'data': data
    }

    return response
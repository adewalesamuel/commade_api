import traceback
from sqlalchemy.exc import SQLAlchemyError
from marshmallow import ValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from werkzeug.exceptions import (
    HTTPException, 
    InternalServerError, 
    UnprocessableEntity,
    BadRequest
)

def handle_error(request, e: Exception):
    code = InternalServerError.code
    name = str(e)
    description = None
    trace = traceback.format_exception(e)

    if isinstance(e, HTTPException):
        code = e.code
        name = e.name
        description = e.description
    
    if isinstance(e, ValidationError):
        code = UnprocessableEntity.code
        name = UnprocessableEntity().name
        description = e.messages

    if isinstance(e, StarletteHTTPException):
            code = e.status_code
            description = e.detail

    if isinstance(e, SQLAlchemyError):
        code = BadRequest.code
        name = e._message()

    return JSONResponse(
        {
            'message': name, 
            'errors': description, 
            'trace': trace
        }, 
        status_code=code # type: ignore
    )
import random
import string
from datetime import datetime, time
import dateutil


def get_random_string(length = 10):
    letters = string.ascii_uppercase + string.digits
    result_str = ''.join(random.choice(letters) for i in range(length))
    return result_str

def has_bearer_token(authorization_header: str) -> bool:
    if (authorization_header is None): return False
    return (
        ('Bearer' in authorization_header or 
        'bearer' in authorization_header) and 
        len(authorization_header.split(' ')) > 1)

def get_bearer_token(authorization_header: str) -> str | None:
    if (has_bearer_token(authorization_header) is False): return None
    return authorization_header.split(' ')[1]

def parse_str_to_date(date: str | None) -> datetime | None:
    if date is None: return None
    try:
        return dateutil.parser.parse(date)
    except dateutil.parser._parser.ParserError:
        return None

def parse_str_to_time(time: str | None) -> time | None:
    if time is None: return None
    try:
        return dateutil.parser.parse(time).time()
    except dateutil.parser._parser.ParserError:
        return None
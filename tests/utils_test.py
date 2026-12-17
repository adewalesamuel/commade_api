
from datetime import datetime, time
from ..utils.string import parse_str_to_time


def test_utils_string_parse_str_to_time_returns_time():
    time = '11:00:00'
    expected = datetime.fromisoformat(f"2020-10-10T{time}").time()
    result = parse_str_to_time(time)

    assert result is not None
    assert type(result) is type(expected)
    assert result == expected
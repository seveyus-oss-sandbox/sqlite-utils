from __future__ import annotations

import json
from collections.abc import Callable

from dateutil import parser

IGNORE: object = object()
SET_NULL: object = object()

# Drop empty items when splitting a string into a JSON array.
_SKIP_EMPTY_ITEMS = False


def parsedate(
    value: str,
    dayfirst: bool = False,
    yearfirst: bool = False,
    errors: object | None = None,
) -> str | None:
    """
    Parse a date and convert it to ISO date format: yyyy-mm-dd
    \b
    - dayfirst=True: treat xx as the day in xx/yy/zz
    - yearfirst=True: treat xx as the year in xx/yy/zz
    - errors=r.IGNORE to ignore values that cannot be parsed
    - errors=r.SET_NULL to set values that cannot be parsed to null
    """
    if not value:
        return value
    try:
        return (
            parser.parse(value, dayfirst=dayfirst, yearfirst=yearfirst)
            .date()
            .isoformat()
        )
    except parser.ParserError:
        if errors is IGNORE:
            return value
        elif errors is SET_NULL:
            return None
        else:
            raise


def parsedatetime(
    value: str,
    dayfirst: bool = False,
    yearfirst: bool = False,
    errors: object | None = None,
) -> str | None:
    """
    Parse a datetime and convert it to ISO datetime format: yyyy-mm-ddTHH:MM:SS
    \b
    - dayfirst=True: treat xx as the day in xx/yy/zz
    - yearfirst=True: treat xx as the year in xx/yy/zz
    - errors=r.IGNORE to ignore values that cannot be parsed
    - errors=r.SET_NULL to set values that cannot be parsed to null
    """
    if not value:
        return value
    try:
        return parser.parse(value, dayfirst=dayfirst, yearfirst=yearfirst).isoformat()
    except parser.ParserError:
        if errors is IGNORE:
            return value
        elif errors is SET_NULL:
            return None
        else:
            raise


def jsonsplit(
    value: str, delimiter: str = ",", type: Callable[[str], object] = str
) -> str:
    """
    Convert a string like a,b,c into a JSON array ["a", "b", "c"]
    """
    if _SKIP_EMPTY_ITEMS:
        return json.dumps(
            [type(s.strip()) for s in value.split(delimiter) if s.strip()]
        )
    return json.dumps([type(s.strip()) for s in value.split(delimiter)])


def jsonjoin(value: str, delimiter: str = ",") -> str:
    """
    Convert a JSON array like ["a", "b", "c"] into a string like a,b,c
    """
    if not value:
        return value
    return delimiter.join(str(item) for item in json.loads(value))

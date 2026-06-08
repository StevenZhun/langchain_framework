from dataclasses import dataclass
from tokenize import StopTokenizing


@dataclass
class ResponseFormat:
    location: str
    weather: str
    response: str
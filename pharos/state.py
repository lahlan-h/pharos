from dataclasses import dataclass
from enum import Enum


class Mode(Enum):
    OPERATION = "operation"
    CONFIGURATION = "configuration"
    ERROR = "error"


@dataclass(frozen=True)
class Settings:
    rs232: str
    hotspot_ssid: str
    hotspot_password: str
    port: int


@dataclass
class State:
    settings: Settings
    mode: Mode = Mode.OPERATION
    plc_online: bool = False
    ethernet_in: bool = False
    ethernet_address: str = ""
    hotspot_online: bool = False
    hotspot_address: str = ""
    internet_online: bool = False
    plc_checked_at: float = 0.0

    # ADDRESS
    # API_PORT
    # LAST_PROGRAM

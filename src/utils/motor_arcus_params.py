from dataclasses import dataclass

@dataclass
class MotorConfigurations:
    """Motor parameters for a single motor."""
    ID: int = 0
    IP: str = ''
    port: int = 0
    firmware_version: str = ''
    model: str = ''

    backlash: int = 5
    max_position: int = 50
    park_position: int = 5
    max_speed: int = 3000
    normal_speed: int = 3000
    low_speed: int = 1000
    max_step: int = 15


@dataclass
class MotorState:
    """Current motor state"""
    encoder: int = 0
    position: int = 0
    homing: bool = False
    initialized: bool = False
    moving: bool = False
    parking: bool = False
    error: bool = False
    alarm: bool = False
    firmware_status: str = "Idle"
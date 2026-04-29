
from src.utils.motor_arcus_params import MotorConfigurations, MotorState
from .config import Config

class Motor():
    def __init__(self, config: Config):
        
        self.config = MotorConfigurations()     # Motor configuration parameters
        self.state = MotorState()               # Current motor state

        self.config.ID = config.device_id
        self.config.IP = config.ip_address
        self.config.port = config.port
        self.config.backlash = config.backlash
        self.config.max_position = config.max_position
        self.config.park_position = config.park_position
        self.config.max_speed = config.max_speed
        self.config.normal_speed = config.normal_speed
        self.config.low_speed = config.low_speed
        self.config.max_step = config.max_step
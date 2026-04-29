# config.py - Device configuration file
# Part of the Focus160MQ template device interface and communication
#
# Author:   Ramon C. Gargalhone <rgargalhone@lna.br> (RCG)
#
# Python Compatibility: Requires Python 3.10 or later

import os
import toml

config_file = "config/config.toml"

# _dict = {}
# _dict = toml.load(config_file)
def get_toml(sect: str, item: str, cfg_file: str = config_file):
    _dict = toml.load(cfg_file)
    if not _dict is {}:
        return _dict[sect][item]
    else:
        return ''

#TODO: Pensar em uma forma que evite ter que carregar toda a configuração cada vez que for mudar uma única configuração no Config
class Config:
    """Device configuration in ``config.toml``"""
    focuser: str = ""
    # ---------------
    # General Section
    # ---------------
    name: str = get_toml('General', 'name')
    simulator_version: str = get_toml('General', 'version')
    
    # ---------------
    # Network Section
    # ---------------
    ip_address: str = get_toml('Network', 'IP')
    port: int = get_toml('Network', 'port')

    # --------------
    # Device Section
    # --------------
    device_id: int = get_toml('Device', 'ID')
    max_step: int = get_toml('Device', 'max_step')
    speed_security: int = get_toml('Device', 'speed_security')
    speed_factor: int = get_toml('Device', 'speed_factor')
    backlash: int = get_toml('Device', 'backlash')
    max_position: int = get_toml('Device', 'pos_max')
    park_position: int = get_toml('Device', 'pos_park')
    max_speed: int = get_toml('Device', 'max_speed')
    normal_speed: int = get_toml('Device', 'normal_speed')
    low_speed: int = get_toml('Device', 'low_speed')
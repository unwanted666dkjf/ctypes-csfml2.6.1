import ctypes

from ..loader import Loader
from ..system.vector3 import sfVector3f


class sfSensorType:
	sfSensorAccelerometer    = 0  # Measures the raw acceleration (m/s^2)
	sfSensorGyroscope        = 1  # Measures the raw rotation rates (degrees/s)
	sfSensorMagnetometer     = 2  # Measures the ambient magnetic field (micro-teslas)
	sfSensorGravity          = 3  # Measures the direction and intensity of gravity (m/s^2)
	sfSensorUserAcceleration = 4  # Measures the direction and intensity of device acceleration (m/s^2)
	sfSensorOrientation      = 5  # Measures the absolute 3D orientation (degrees)

	sfSensorCount            = 6  # Keep last -- the total number of sensor types


Loader.WINDOW.sfSensor_isAvailable.restype = ctypes.c_int
Loader.WINDOW.sfSensor_isAvailable.argtypes = [ctypes.c_int]

def sfSensor_isAvailable(sensor):	
	'''
	Args:
		sensor: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfSensor_isAvailable(sensor)


Loader.WINDOW.sfSensor_setEnabled.restype = None
Loader.WINDOW.sfSensor_setEnabled.argtypes = [ctypes.c_int, ctypes.c_int]

def sfSensor_setEnabled(sensor, enabled):	
	'''
	Args:
		sensor: ctypes.c_int
		enabled: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfSensor_setEnabled(enabled, sensor)


Loader.WINDOW.sfSensor_getValue.restype = sfVector3f
Loader.WINDOW.sfSensor_getValue.argtypes = [ctypes.c_int]

def sfSensor_getValue(sensor):	
	'''
	Args:
		sensor: ctypes.c_int
	Returns:
		sfVector3f
	'''
	return Loader.WINDOW.sfSensor_getValue(sensor)


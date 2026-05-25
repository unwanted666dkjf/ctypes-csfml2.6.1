import ctypes

from ..loader import Loader


class sfTime(ctypes.Structure):
	_fields_ = [
		('microseconds', ctypes.c_longlong),
	]


Loader.SYSTEM.sfTime_asSeconds.restype = ctypes.c_float
Loader.SYSTEM.sfTime_asSeconds.argtypes = [sfTime]

def sfTime_asSeconds(time):	
	'''
	Args:
		time: sfTime
	Returns:
		ctypes.c_float
	'''
	return Loader.SYSTEM.sfTime_asSeconds(time)


Loader.SYSTEM.sfTime_asMilliseconds.restype = ctypes.c_int32
Loader.SYSTEM.sfTime_asMilliseconds.argtypes = [sfTime]

def sfTime_asMilliseconds(time):	
	'''
	Args:
		time: sfTime
	Returns:
		ctypes.c_int32
	'''
	return Loader.SYSTEM.sfTime_asMilliseconds(time)


Loader.SYSTEM.sfTime_asMicroseconds.restype = ctypes.c_longlong
Loader.SYSTEM.sfTime_asMicroseconds.argtypes = [sfTime]

def sfTime_asMicroseconds(time):	
	'''
	Args:
		time: sfTime
	Returns:
		ctypes.c_longlong
	'''
	return Loader.SYSTEM.sfTime_asMicroseconds(time)


Loader.SYSTEM.sfSeconds.restype = sfTime
Loader.SYSTEM.sfSeconds.argtypes = [ctypes.c_float]

def sfSeconds(amount):	
	'''
	Args:
		amount: ctypes.c_float
	Returns:
		sfTime
	'''
	return Loader.SYSTEM.sfSeconds(amount)


Loader.SYSTEM.sfMilliseconds.restype = sfTime
Loader.SYSTEM.sfMilliseconds.argtypes = [ctypes.c_int32]

def sfMilliseconds(amount):	
	'''
	Args:
		amount: ctypes.c_int32
	Returns:
		sfTime
	'''
	return Loader.SYSTEM.sfMilliseconds(amount)


Loader.SYSTEM.sfMicroseconds.restype = sfTime
Loader.SYSTEM.sfMicroseconds.argtypes = [ctypes.c_longlong]

def sfMicroseconds(amount):	
	'''
	Args:
		amount: ctypes.c_longlong
	Returns:
		sfTime
	'''
	return Loader.SYSTEM.sfMicroseconds(amount)


import ctypes

from .time import sfTime

from ..loader import Loader


Loader.SYSTEM.sfSleep.restype = None
Loader.SYSTEM.sfSleep.argtypes = [sfTime]

def sfSleep(duration):	
	'''
	Args:
		duration: sfTime
	Returns:
		None
	'''
	return Loader.SYSTEM.sfSleep(duration)


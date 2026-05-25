import ctypes

from .time import sfTime
from .types import sfClock

from ..loader import Loader


Loader.SYSTEM.sfClock_create.restype = ctypes.POINTER(sfClock)

def sfClock_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfClock)
	'''
	return Loader.SYSTEM.sfClock_create()


Loader.SYSTEM.sfClock_copy.restype = ctypes.POINTER(sfClock)
Loader.SYSTEM.sfClock_copy.argtypes = [ctypes.POINTER(sfClock)]

def sfClock_copy(clock):	
	'''
	Args:
		clock: ctypes.POINTER(sfClock)
	Returns:
		ctypes.POINTER(sfClock)
	'''
	return Loader.SYSTEM.sfClock_copy(clock)


Loader.SYSTEM.sfClock_destroy.restype = None
Loader.SYSTEM.sfClock_destroy.argtypes = [ctypes.POINTER(sfClock)]

def sfClock_destroy(clock):	
	'''
	Args:
		clock: ctypes.POINTER(sfClock)
	Returns:
		None
	'''
	return Loader.SYSTEM.sfClock_destroy(clock)


Loader.SYSTEM.sfClock_getElapsedTime.restype = sfTime
Loader.SYSTEM.sfClock_getElapsedTime.argtypes = [ctypes.POINTER(sfClock)]

def sfClock_getElapsedTime(clock):	
	'''
	Args:
		clock: ctypes.POINTER(sfClock)
	Returns:
		sfTime
	'''
	return Loader.SYSTEM.sfClock_getElapsedTime(clock)


Loader.SYSTEM.sfClock_restart.restype = sfTime
Loader.SYSTEM.sfClock_restart.argtypes = [ctypes.POINTER(sfClock)]

def sfClock_restart(clock):	
	'''
	Args:
		clock: ctypes.POINTER(sfClock)
	Returns:
		sfTime
	'''
	return Loader.SYSTEM.sfClock_restart(clock)


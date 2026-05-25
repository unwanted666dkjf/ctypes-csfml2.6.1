import ctypes

from ..loader import Loader
from ..system.vector3 import sfVector3f


Loader.AUDIO.sfListener_setGlobalVolume.restype = None
Loader.AUDIO.sfListener_setGlobalVolume.argtypes = [ctypes.c_float]

def sfListener_setGlobalVolume(volume):	
	'''
	Args:
		volume: ctypes.c_float
	Returns:
		None
	'''
	return Loader.AUDIO.sfListener_setGlobalVolume(volume)


Loader.AUDIO.sfListener_getGlobalVolume.restype = ctypes.c_float

def sfListener_getGlobalVolume():	
	'''
	Args:
		void: None
	Returns:
		ctypes.c_float
	'''
	return Loader.AUDIO.sfListener_getGlobalVolume()


Loader.AUDIO.sfListener_setPosition.restype = None
Loader.AUDIO.sfListener_setPosition.argtypes = [sfVector3f]

def sfListener_setPosition(position):	
	'''
	Args:
		position: sfVector3f
	Returns:
		None
	'''
	return Loader.AUDIO.sfListener_setPosition(position)


Loader.AUDIO.sfListener_getPosition.restype = sfVector3f

def sfListener_getPosition():	
	'''
	Args:
		void: None
	Returns:
		sfVector3f
	'''
	return Loader.AUDIO.sfListener_getPosition()


Loader.AUDIO.sfListener_setDirection.restype = None
Loader.AUDIO.sfListener_setDirection.argtypes = [sfVector3f]

def sfListener_setDirection(direction):	
	'''
	Args:
		direction: sfVector3f
	Returns:
		None
	'''
	return Loader.AUDIO.sfListener_setDirection(direction)


Loader.AUDIO.sfListener_getDirection.restype = sfVector3f

def sfListener_getDirection():	
	'''
	Args:
		void: None
	Returns:
		sfVector3f
	'''
	return Loader.AUDIO.sfListener_getDirection()


Loader.AUDIO.sfListener_setUpVector.restype = None
Loader.AUDIO.sfListener_setUpVector.argtypes = [sfVector3f]

def sfListener_setUpVector(upVector):	
	'''
	Args:
		upVector: sfVector3f
	Returns:
		None
	'''
	return Loader.AUDIO.sfListener_setUpVector(upVector)


Loader.AUDIO.sfListener_getUpVector.restype = sfVector3f

def sfListener_getUpVector():	
	'''
	Args:
		void: None
	Returns:
		sfVector3f
	'''
	return Loader.AUDIO.sfListener_getUpVector()


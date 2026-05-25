import ctypes

from .types import (
	sfSound,
	sfSoundBuffer
)

from ..loader import Loader

from ..system.time import sfTime
from ..system.vector3 import sfVector3f


Loader.AUDIO.sfSound_create.restype = ctypes.POINTER(sfSound)

def sfSound_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfSound)
	'''
	return Loader.AUDIO.sfSound_create()


Loader.AUDIO.sfSound_copy.restype = ctypes.POINTER(sfSound)
Loader.AUDIO.sfSound_copy.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_copy(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		ctypes.POINTER(sfSound)
	'''
	return Loader.AUDIO.sfSound_copy(sound)


Loader.AUDIO.sfSound_destroy.restype = None
Loader.AUDIO.sfSound_destroy.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_destroy(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_destroy(sound)


Loader.AUDIO.sfSound_play.restype = None
Loader.AUDIO.sfSound_play.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_play(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_play(sound)


Loader.AUDIO.sfSound_pause.restype = None
Loader.AUDIO.sfSound_pause.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_pause(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_pause(sound)


Loader.AUDIO.sfSound_stop.restype = None
Loader.AUDIO.sfSound_stop.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_stop(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_stop(sound)


Loader.AUDIO.sfSound_setBuffer.restype = None
Loader.AUDIO.sfSound_setBuffer.argtypes = [ctypes.POINTER(sfSound), ctypes.POINTER(sfSoundBuffer)]

def sfSound_setBuffer(sound, buffer):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
		buffer: ctypes.POINTER(sfSoundBuffer)
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_setBuffer(sound, buffer)


Loader.AUDIO.sfSound_getBuffer.restype = ctypes.POINTER(sfSoundBuffer)
Loader.AUDIO.sfSound_getBuffer.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_getBuffer(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		ctypes.POINTER(sfSoundBuffer)
	'''
	return Loader.AUDIO.sfSound_getBuffer(sound)


Loader.AUDIO.sfSound_setLoop.restype = None
Loader.AUDIO.sfSound_setLoop.argtypes = [ctypes.POINTER(sfSound), ctypes.c_int]

def sfSound_setLoop(sound, loop):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
		loop: ctypes.c_int
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_setLoop(sound, loop)


Loader.AUDIO.sfSound_getLoop.restype = ctypes.c_int
Loader.AUDIO.sfSound_getLoop.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_getLoop(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		ctypes.c_int
	'''
	return Loader.AUDIO.sfSound_getLoop(sound)


Loader.AUDIO.sfSound_getStatus.restype = ctypes.c_int
Loader.AUDIO.sfSound_getStatus.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_getStatus(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		ctypes.c_int
	'''
	return Loader.AUDIO.sfSound_getStatus(sound)


Loader.AUDIO.sfSound_setPitch.restype = None
Loader.AUDIO.sfSound_setPitch.argtypes = [ctypes.POINTER(sfSound), ctypes.c_float]

def sfSound_setPitch(sound, pitch):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
		pitch: ctypes.c_float
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_setPitch(sound, pitch)


Loader.AUDIO.sfSound_setVolume.restype = None
Loader.AUDIO.sfSound_setVolume.argtypes = [ctypes.POINTER(sfSound), ctypes.c_float]

def sfSound_setVolume(sound, volume):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
		volume: ctypes.c_float
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_setVolume(sound, volume)


Loader.AUDIO.sfSound_setPosition.restype = None
Loader.AUDIO.sfSound_setPosition.argtypes = [ctypes.POINTER(sfSound), sfVector3f]

def sfSound_setPosition(sound, position):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
		position: sfVector3f
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_setPosition(sound, position)


Loader.AUDIO.sfSound_setRelativeToListener.restype = None
Loader.AUDIO.sfSound_setRelativeToListener.argtypes = [ctypes.POINTER(sfSound), ctypes.c_int]

def sfSound_setRelativeToListener(sound, relative):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
		relative: ctypes.c_int
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_setRelativeToListener(sound, relative)


Loader.AUDIO.sfSound_setMinDistance.restype = None
Loader.AUDIO.sfSound_setMinDistance.argtypes = [ctypes.POINTER(sfSound), ctypes.c_float]

def sfSound_setMinDistance(sound, distance):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
		distance: ctypes.c_float
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_setMinDistance(sound, distance)


Loader.AUDIO.sfSound_setAttenuation.restype = None
Loader.AUDIO.sfSound_setAttenuation.argtypes = [ctypes.POINTER(sfSound), ctypes.c_float]

def sfSound_setAttenuation(sound, attenuation):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
		attenuation: ctypes.c_float
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_setAttenuation(sound, attenuation)


Loader.AUDIO.sfSound_setPlayingOffset.restype = None
Loader.AUDIO.sfSound_setPlayingOffset.argtypes = [ctypes.POINTER(sfSound), sfTime]

def sfSound_setPlayingOffset(sound, timeOffset):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
		timeOffset: sfTime
	Returns:
		None
	'''
	return Loader.AUDIO.sfSound_setPlayingOffset(sound, timeOffset)


Loader.AUDIO.sfSound_getPitch.restype = ctypes.c_float
Loader.AUDIO.sfSound_getPitch.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_getPitch(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		ctypes.c_float
	'''
	return Loader.AUDIO.sfSound_getPitch(sound)


Loader.AUDIO.sfSound_getVolume.restype = ctypes.c_float
Loader.AUDIO.sfSound_getVolume.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_getVolume(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		ctypes.c_float
	'''
	return Loader.AUDIO.sfSound_getVolume(sound)


Loader.AUDIO.sfSound_getPosition.restype = sfVector3f
Loader.AUDIO.sfSound_getPosition.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_getPosition(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		sfVector3f
	'''
	return Loader.AUDIO.sfSound_getPosition(sound)


Loader.AUDIO.sfSound_isRelativeToListener.restype = ctypes.c_int
Loader.AUDIO.sfSound_isRelativeToListener.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_isRelativeToListener(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		ctypes.c_int
	'''
	return Loader.AUDIO.sfSound_isRelativeToListener(sound)


Loader.AUDIO.sfSound_getMinDistance.restype = ctypes.c_float
Loader.AUDIO.sfSound_getMinDistance.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_getMinDistance(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		ctypes.c_float
	'''
	return Loader.AUDIO.sfSound_getMinDistance(sound)


Loader.AUDIO.sfSound_getAttenuation.restype = ctypes.c_float
Loader.AUDIO.sfSound_getAttenuation.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_getAttenuation(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		ctypes.c_float
	'''
	return Loader.AUDIO.sfSound_getAttenuation(sound)


Loader.AUDIO.sfSound_getPlayingOffset.restype = sfTime
Loader.AUDIO.sfSound_getPlayingOffset.argtypes = [ctypes.POINTER(sfSound)]

def sfSound_getPlayingOffset(sound):	
	'''
	Args:
		sound: ctypes.POINTER(sfSound)
	Returns:
		sfTime
	'''
	return Loader.AUDIO.sfSound_getPlayingOffset(sound)


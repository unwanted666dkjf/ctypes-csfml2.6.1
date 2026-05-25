import ctypes

from .types import sfMusic

from ..loader import Loader

from ..system.time import sfTime
from ..system.vector3 import sfVector3f


class sfTimeSpan(ctypes.Structure):
	
	_fields_ = [
		('offset', sfTime),
		('length', sfTime),
	]


Loader.AUDIO.sfMusic_createFromFile.restype = ctypes.POINTER(sfMusic)
Loader.AUDIO.sfMusic_createFromFile.argtypes = [ctypes.c_char_p]

def sfMusic_createFromFile(filename):
	'''
	Args:
		filename: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfMusic)
	'''
	return Loader.AUDIO.sfMusic_createFromFile(filename)


Loader.AUDIO.sfMusic_createFromMemory.restype = ctypes.POINTER(sfMusic)
Loader.AUDIO.sfMusic_createFromMemory.argtypes = [ctypes.c_void_p, ctypes.c_ulonglong]

def sfMusic_createFromMemory(data, sizeInBytes):	
	'''
	Args:
		data: ctypes.c_void_p
		sizeInBytes: ctypes.c_ulonglong
	Returns:
		ctypes.POINTER(sfMusic)
	'''
	return Loader.AUDIO.sfMusic_createFromMemory(data, sizeInBytes)


Loader.AUDIO.sfMusic_destroy.restype = None
Loader.AUDIO.sfMusic_destroy.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_destroy(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_destroy(music)


Loader.AUDIO.sfMusic_setLoop.restype = None
Loader.AUDIO.sfMusic_setLoop.argtypes = [ctypes.POINTER(sfMusic), ctypes.c_int]

def sfMusic_setLoop(music, loop):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
		loop: ctypes.c_int
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_setLoop(music, loop)


Loader.AUDIO.sfMusic_getLoop.restype = ctypes.c_int
Loader.AUDIO.sfMusic_getLoop.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getLoop(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		ctypes.c_int
	'''
	return Loader.AUDIO.sfMusic_getLoop(music)


Loader.AUDIO.sfMusic_getDuration.restype = sfTime
Loader.AUDIO.sfMusic_getDuration.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getDuration(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		sfTime
	'''
	return Loader.AUDIO.sfMusic_getDuration(music)


Loader.AUDIO.sfMusic_getLoopPoints.restype = sfTimeSpan
Loader.AUDIO.sfMusic_getLoopPoints.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getLoopPoints(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		sfTimeSpan
	'''
	return Loader.AUDIO.sfMusic_getLoopPoints(music)


Loader.AUDIO.sfMusic_setLoopPoints.restype = None
Loader.AUDIO.sfMusic_setLoopPoints.argtypes = [ctypes.POINTER(sfMusic), sfTimeSpan]

def sfMusic_setLoopPoints(music, timePoints):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
		timePoints: sfTimeSpan
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_setLoopPoints(music, timePoints)


Loader.AUDIO.sfMusic_play.restype = None
Loader.AUDIO.sfMusic_play.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_play(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_play(music)


Loader.AUDIO.sfMusic_pause.restype = None
Loader.AUDIO.sfMusic_pause.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_pause(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_pause(music)


Loader.AUDIO.sfMusic_stop.restype = None
Loader.AUDIO.sfMusic_stop.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_stop(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_stop(music)


Loader.AUDIO.sfMusic_getChannelCount.restype = ctypes.c_uint
Loader.AUDIO.sfMusic_getChannelCount.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getChannelCount(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		ctypes.c_uint
	'''
	return Loader.AUDIO.sfMusic_getChannelCount(music)


Loader.AUDIO.sfMusic_getSampleRate.restype = ctypes.c_uint
Loader.AUDIO.sfMusic_getSampleRate.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getSampleRate(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		ctypes.c_uint
	'''
	return Loader.AUDIO.sfMusic_getSampleRate(music)


Loader.AUDIO.sfMusic_getStatus.restype = ctypes.c_int
Loader.AUDIO.sfMusic_getStatus.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getStatus(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		ctypes.c_int
	'''
	return Loader.AUDIO.sfMusic_getStatus(music)


Loader.AUDIO.sfMusic_getPlayingOffset.restype = sfTime
Loader.AUDIO.sfMusic_getPlayingOffset.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getPlayingOffset(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		sfTime
	'''
	return Loader.AUDIO.sfMusic_getPlayingOffset(music)


Loader.AUDIO.sfMusic_setPitch.restype = None
Loader.AUDIO.sfMusic_setPitch.argtypes = [ctypes.POINTER(sfMusic), ctypes.c_float]

def sfMusic_setPitch(music, pitch):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
		pitch: ctypes.c_float
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_setPitch(music, pitch)


Loader.AUDIO.sfMusic_setVolume.restype = None
Loader.AUDIO.sfMusic_setVolume.argtypes = [ctypes.POINTER(sfMusic), ctypes.c_float]

def sfMusic_setVolume(music, volume):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
		volume: ctypes.c_float
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_setVolume(music, volume)


Loader.AUDIO.sfMusic_setPosition.restype = None
Loader.AUDIO.sfMusic_setPosition.argtypes = [ctypes.POINTER(sfMusic), sfVector3f]

def sfMusic_setPosition(music, position):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
		position: sfVector3f
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_setPosition(music, position)


Loader.AUDIO.sfMusic_setRelativeToListener.restype = None
Loader.AUDIO.sfMusic_setRelativeToListener.argtypes = [ctypes.POINTER(sfMusic), ctypes.c_int]

def sfMusic_setRelativeToListener(music, relative):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
		relative: ctypes.c_int
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_setRelativeToListener(music, relative)


Loader.AUDIO.sfMusic_setMinDistance.restype = None
Loader.AUDIO.sfMusic_setMinDistance.argtypes = [ctypes.POINTER(sfMusic), ctypes.c_float]

def sfMusic_setMinDistance(music, distance):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
		distance: ctypes.c_float
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_setMinDistance(music, distance)


Loader.AUDIO.sfMusic_setAttenuation.restype = None
Loader.AUDIO.sfMusic_setAttenuation.argtypes = [ctypes.POINTER(sfMusic), ctypes.c_float]

def sfMusic_setAttenuation(music, attenuation):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
		attenuation: ctypes.c_float
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_setAttenuation(music, attenuation)


Loader.AUDIO.sfMusic_setPlayingOffset.restype = None
Loader.AUDIO.sfMusic_setPlayingOffset.argtypes = [ctypes.POINTER(sfMusic), sfTime]

def sfMusic_setPlayingOffset(music, timeOffset):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
		timeOffset: sfTime
	Returns:
		None
	'''
	return Loader.AUDIO.sfMusic_setPlayingOffset(music, timeOffset)


Loader.AUDIO.sfMusic_getPitch.restype = ctypes.c_float
Loader.AUDIO.sfMusic_getPitch.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getPitch(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		ctypes.c_float
	'''
	return Loader.AUDIO.sfMusic_getPitch(music)


Loader.AUDIO.sfMusic_getVolume.restype = ctypes.c_float
Loader.AUDIO.sfMusic_getVolume.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getVolume(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		ctypes.c_float
	'''
	return Loader.AUDIO.sfMusic_getVolume(music)


Loader.AUDIO.sfMusic_getPosition.restype = sfVector3f
Loader.AUDIO.sfMusic_getPosition.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getPosition(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		sfVector3f
	'''
	return Loader.AUDIO.sfMusic_getPosition(music)


Loader.AUDIO.sfMusic_isRelativeToListener.restype = ctypes.c_int
Loader.AUDIO.sfMusic_isRelativeToListener.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_isRelativeToListener(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		ctypes.c_int
	'''
	return Loader.AUDIO.sfMusic_isRelativeToListener(music)


Loader.AUDIO.sfMusic_getMinDistance.restype = ctypes.c_float
Loader.AUDIO.sfMusic_getMinDistance.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getMinDistance(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		ctypes.c_float
	'''
	return Loader.AUDIO.sfMusic_getMinDistance(music)


Loader.AUDIO.sfMusic_getAttenuation.restype = ctypes.c_float
Loader.AUDIO.sfMusic_getAttenuation.argtypes = [ctypes.POINTER(sfMusic)]

def sfMusic_getAttenuation(music):	
	'''
	Args:
		music: ctypes.POINTER(sfMusic)
	Returns:
		ctypes.c_float
	'''
	return Loader.AUDIO.sfMusic_getAttenuation(music)


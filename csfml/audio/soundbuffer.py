import ctypes

from .types import sfSoundBuffer

from ..loader import Loader
from ..system.time import sfTime


Loader.AUDIO.sfSoundBuffer_createFromFile.restype = ctypes.POINTER(sfSoundBuffer)
Loader.AUDIO.sfSoundBuffer_createFromFile.argtypes = [ctypes.c_char_p]

def sfSoundBuffer_createFromFile(filename):	
	'''
	Args:
		filename: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfSoundBuffer)
	'''
	return Loader.AUDIO.sfSoundBuffer_createFromFile(filename)


Loader.AUDIO.sfSoundBuffer_createFromMemory.restype = ctypes.POINTER(sfSoundBuffer)
Loader.AUDIO.sfSoundBuffer_createFromMemory.argtypes = [ctypes.c_void_p, ctypes.c_ulonglong]

def sfSoundBuffer_createFromMemory(data, sizeInBytes):	
	'''
	Args:
		data: ctypes.c_void_p
		sizeInBytes: ctypes.c_ulonglong
	Returns:
		ctypes.POINTER(sfSoundBuffer)
	'''
	return Loader.AUDIO.sfSoundBuffer_createFromMemory(data, sizeInBytes)


Loader.AUDIO.sfSoundBuffer_createFromSamples.restype = ctypes.POINTER(sfSoundBuffer)
Loader.AUDIO.sfSoundBuffer_createFromSamples.argtypes = [ctypes.POINTER(ctypes.c_int16), ctypes.c_ulonglong, ctypes.c_uint, ctypes.c_uint]

def sfSoundBuffer_createFromSamples(samples, sampleCount, channelCount, sampleRate):	
	'''
	Args:
		samples: ctypes.POINTER(ctypes.c_int16)
		sampleCount: ctypes.c_ulonglong
		channelCount: ctypes.c_uint
		sampleRate: ctypes.c_uint
	Returns:
		ctypes.POINTER(sfSoundBuffer)
	'''
	return Loader.AUDIO.sfSoundBuffer_createFromSamples(samples, sampleCount, channelCount, sampleRate)


Loader.AUDIO.sfSoundBuffer_copy.restype = ctypes.POINTER(sfSoundBuffer)
Loader.AUDIO.sfSoundBuffer_copy.argtypes = [ctypes.POINTER(sfSoundBuffer)]

def sfSoundBuffer_copy(soundBuffer):	
	'''
	Args:
		soundBuffer: ctypes.POINTER(sfSoundBuffer)
	Returns:
		ctypes.POINTER(sfSoundBuffer)
	'''
	return Loader.AUDIO.sfSoundBuffer_copy(soundBuffer)


Loader.AUDIO.sfSoundBuffer_destroy.restype = None
Loader.AUDIO.sfSoundBuffer_destroy.argtypes = [ctypes.POINTER(sfSoundBuffer)]

def sfSoundBuffer_destroy(soundBuffer):	
	'''
	Args:
		soundBuffer: ctypes.POINTER(sfSoundBuffer)
	Returns:
		None
	'''
	return Loader.AUDIO.sfSoundBuffer_destroy(soundBuffer)


Loader.AUDIO.sfSoundBuffer_saveToFile.restype = ctypes.c_int
Loader.AUDIO.sfSoundBuffer_saveToFile.argtypes = [ctypes.POINTER(sfSoundBuffer), ctypes.c_char_p]

def sfSoundBuffer_saveToFile(soundBuffer, filename):	
	'''
	Args:
		soundBuffer: ctypes.POINTER(sfSoundBuffer)
		filename: ctypes.c_char_p
	Returns:
		ctypes.c_int
	'''
	return Loader.AUDIO.sfSoundBuffer_saveToFile(soundBuffer, filename)


Loader.AUDIO.sfSoundBuffer_getSamples.restype = ctypes.POINTER(ctypes.c_int16)
Loader.AUDIO.sfSoundBuffer_getSamples.argtypes = [ctypes.POINTER(sfSoundBuffer)]

def sfSoundBuffer_getSamples(soundBuffer):	
	'''
	Args:
		soundBuffer: ctypes.POINTER(sfSoundBuffer)
	Returns:
		ctypes.POINTER(ctypes.c_int16)
	'''
	return Loader.AUDIO.sfSoundBuffer_getSamples(soundBuffer)


Loader.AUDIO.sfSoundBuffer_getSampleCount.restype = ctypes.c_ulonglong
Loader.AUDIO.sfSoundBuffer_getSampleCount.argtypes = [ctypes.POINTER(sfSoundBuffer)]

def sfSoundBuffer_getSampleCount(soundBuffer):	
	'''
	Args:
		soundBuffer: ctypes.POINTER(sfSoundBuffer)
	Returns:
		ctypes.c_ulonglong
	'''
	return Loader.AUDIO.sfSoundBuffer_getSampleCount(soundBuffer)


Loader.AUDIO.sfSoundBuffer_getSampleRate.restype = ctypes.c_uint
Loader.AUDIO.sfSoundBuffer_getSampleRate.argtypes = [ctypes.POINTER(sfSoundBuffer)]

def sfSoundBuffer_getSampleRate(soundBuffer):	
	'''
	Args:
		soundBuffer: ctypes.POINTER(sfSoundBuffer)
	Returns:
		ctypes.c_uint
	'''
	return Loader.AUDIO.sfSoundBuffer_getSampleRate(soundBuffer)


Loader.AUDIO.sfSoundBuffer_getChannelCount.restype = ctypes.c_uint
Loader.AUDIO.sfSoundBuffer_getChannelCount.argtypes = [ctypes.POINTER(sfSoundBuffer)]

def sfSoundBuffer_getChannelCount(soundBuffer):	
	'''
	Args:
		soundBuffer: ctypes.POINTER(sfSoundBuffer)
	Returns:
		ctypes.c_uint
	'''
	return Loader.AUDIO.sfSoundBuffer_getChannelCount(soundBuffer)


Loader.AUDIO.sfSoundBuffer_getDuration.restype = sfTime
Loader.AUDIO.sfSoundBuffer_getDuration.argtypes = [ctypes.POINTER(sfSoundBuffer)]

def sfSoundBuffer_getDuration(soundBuffer):	
	'''
	Args:
		soundBuffer: ctypes.POINTER(sfSoundBuffer)
	Returns:
		sfTime
	'''
	return Loader.AUDIO.sfSoundBuffer_getDuration(soundBuffer)


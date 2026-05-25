import ctypes

from ..loader import Loader


class sfVideoMode(ctypes.Structure):
	_fields_ = [
		('width', ctypes.c_uint),
		('height', ctypes.c_uint),
		('bitsPerPixel', ctypes.c_uint),
	]


Loader.WINDOW.sfVideoMode_getDesktopMode.restype = sfVideoMode

def sfVideoMode_getDesktopMode():
	'''
	Args:
		void: None
	Returns:
		sfVideoMode
	'''
	return Loader.WINDOW.sfVideoMode_getDesktopMode()


Loader.WINDOW.sfVideoMode_getFullscreenModes.restype = ctypes.POINTER(sfVideoMode)
Loader.WINDOW.sfVideoMode_getFullscreenModes.argtypes = [ctypes.POINTER(ctypes.c_ulonglong)]

def sfVideoMode_getFullscreenModes(count):	
	'''
	Args:
		count: ctypes.POINTER(ctypes.c_ulonglong)
	Returns:
		ctypes.POINTER(sfVideoMode)
	'''
	return Loader.WINDOW.sfVideoMode_getFullscreenModes(count)


Loader.WINDOW.sfVideoMode_isValid.restype = ctypes.c_int
Loader.WINDOW.sfVideoMode_isValid.argtypes = [sfVideoMode]

def sfVideoMode_isValid(mode):	
	'''
	Args:
		mode: sfVideoMode
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfVideoMode_isValid(mode)


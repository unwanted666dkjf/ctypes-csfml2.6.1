import ctypes

from .types import (
	sfWindow,
	sfWindowBase
)

from ..loader import Loader
from ..system.vector2 import sfVector2i


Loader.WINDOW.sfTouch_isDown.restype = ctypes.c_int
Loader.WINDOW.sfTouch_isDown.argtypes = [ctypes.c_uint]

def sfTouch_isDown(finger):	
	'''
	Args:
		finger: ctypes.c_uint
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfTouch_isDown(finger)


Loader.WINDOW.sfTouch_getPosition.restype = sfVector2i
Loader.WINDOW.sfTouch_getPosition.argtypes = [ctypes.c_uint, ctypes.POINTER(sfWindowBase)]

def sfTouch_getPosition(finger, relativeTo):	
	'''
	Args:
		finger: ctypes.c_uint
		relativeTo: ctypes.POINTER(sfWindowBase)
	Returns:
		sfVector2i
	'''
	return Loader.WINDOW.sfTouch_getPosition(relativeTo, finger)


Loader.WINDOW.sfTouch_getPositionWindowBase.restype = sfVector2i
Loader.WINDOW.sfTouch_getPositionWindowBase.argtypes = [ctypes.c_uint, ctypes.POINTER(sfWindowBase)]

def sfTouch_getPositionWindowBase(finger, relativeTo):	
	'''
	Args:
		finger: ctypes.c_uint
		relativeTo: ctypes.POINTER(sfWindowBase)
	Returns:
		sfVector2i
	'''
	return Loader.WINDOW.sfTouch_getPositionWindowBase(relativeTo, finger)


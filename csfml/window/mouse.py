import ctypes

from .types import (
	sfWindow,
	sfWindowBase
)

from ..loader import Loader
from ..system.vector2 import sfVector2i


class sfMouseButton:
	sfMouseLeft       = 0  # The left mouse button
	sfMouseRight      = 1  # The right mouse button
	sfMouseMiddle     = 2  # The middle (wheel) mouse button
	sfMouseXButton1   = 3  # The first extra mouse button
	sfMouseXButton2   = 4  # The second extra mouse button

	sfMouseButtonCount = 5  # Keep last -- the total number of mouse buttons


class sfMouseWheel:
	sfMouseVerticalWheel    = 0  # The vertical mouse wheel
	sfMouseHorizontalWheel  = 1  # The horizontal mouse wheel


Loader.WINDOW.sfMouse_isButtonPressed.restype = ctypes.c_int
Loader.WINDOW.sfMouse_isButtonPressed.argtypes = [ctypes.c_int]

def sfMouse_isButtonPressed(button):	
	'''
	Args:
		button: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfMouse_isButtonPressed(button)


Loader.WINDOW.sfMouse_getPosition.restype = sfVector2i
Loader.WINDOW.sfMouse_getPosition.argtypes = [ctypes.POINTER(sfWindow)]

def sfMouse_getPosition(relativeTo):	
	'''
	Args:
		relativeTo: ctypes.POINTER(sfWindow)
	Returns:
		sfVector2i
	'''
	return Loader.WINDOW.sfMouse_getPosition(relativeTo)


Loader.WINDOW.sfMouse_setPosition.restype = None
Loader.WINDOW.sfMouse_setPosition.argtypes = [sfVector2i, ctypes.POINTER(sfWindow)]

def sfMouse_setPosition(position, relativeTo):	
	'''
	Args:
		position: sfVector2i
		relativeTo: ctypes.POINTER(sfWindow)
	Returns:
		None
	'''
	return Loader.WINDOW.sfMouse_setPosition(position, relativeTo)


Loader.WINDOW.sfMouse_getPositionWindowBase.restype = sfVector2i
Loader.WINDOW.sfMouse_getPositionWindowBase.argtypes = [ctypes.POINTER(sfWindowBase)]

def sfMouse_getPositionWindowBase(relativeTo):	
	'''
	Args:
		relativeTo: ctypes.POINTER(sfWindowBase)
	Returns:
		sfVector2i
	'''
	return Loader.WINDOW.sfMouse_getPositionWindowBase(relativeTo)


Loader.WINDOW.sfMouse_setPositionWindowBase.restype = None
Loader.WINDOW.sfMouse_setPositionWindowBase.argtypes = [sfVector2i, ctypes.POINTER(sfWindowBase)]

def sfMouse_setPositionWindowBase(position, relativeTo):	
	'''
	Args:
		position: sfVector2i
		relativeTo: ctypes.POINTER(sfWindowBase)
	Returns:
		None
	'''
	return Loader.WINDOW.sfMouse_setPositionWindowBase(position, relativeTo)


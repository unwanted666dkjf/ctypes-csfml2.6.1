import ctypes

from ..loader import Loader
from ..system.vector2 import (
	sfVector2f,
	sfVector2i
)


class sfFloatRect(ctypes.Structure):
	_fields_ = [
		('left', ctypes.c_float),
		('top', ctypes.c_float),
		('width', ctypes.c_float),
		('height', ctypes.c_float),
	]


class sfIntRect(ctypes.Structure):
	_fields_ = [
		('left', ctypes.c_int),
		('top', ctypes.c_int),
		('width', ctypes.c_int),
		('height', ctypes.c_int),
	]


Loader.GRAPHICS.sfFloatRect_contains.restype = ctypes.c_int
Loader.GRAPHICS.sfFloatRect_contains.argtypes = [ctypes.POINTER(sfFloatRect), ctypes.c_float, ctypes.c_float]

def sfFloatRect_contains(rect, x, y):	
	'''
	Args:
		rect: ctypes.POINTER(sfFloatRect)
		x: ctypes.c_float
		y: ctypes.c_float
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfFloatRect_contains(rect, x, y)


Loader.GRAPHICS.sfIntRect_contains.restype = ctypes.c_int
Loader.GRAPHICS.sfIntRect_contains.argtypes = [ctypes.POINTER(sfIntRect), ctypes.c_int, ctypes.c_int]

def sfIntRect_contains(rect, x, y):	
	'''
	Args:
		rect: ctypes.POINTER(sfIntRect)
		x: ctypes.c_int
		y: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfIntRect_contains(rect, x, y)


Loader.GRAPHICS.sfFloatRect_intersects.restype = ctypes.c_int
Loader.GRAPHICS.sfFloatRect_intersects.argtypes = [ctypes.POINTER(sfFloatRect), ctypes.POINTER(sfFloatRect), ctypes.POINTER(sfFloatRect)]

def sfFloatRect_intersects(rect1, rect2, intersection):	
	'''
	Args:
		rect1: ctypes.POINTER(sfFloatRect)
		rect2: ctypes.POINTER(sfFloatRect)
		intersection: ctypes.POINTER(sfFloatRect)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfFloatRect_intersects(rect1, rect2, intersection)


Loader.GRAPHICS.sfIntRect_intersects.restype = ctypes.c_int
Loader.GRAPHICS.sfIntRect_intersects.argtypes = [ctypes.POINTER(sfIntRect), ctypes.POINTER(sfIntRect), ctypes.POINTER(sfIntRect)]

def sfIntRect_intersects(rect1, rect2, intersection):	
	'''
	Args:
		rect1: ctypes.POINTER(sfIntRect)
		rect2: ctypes.POINTER(sfIntRect)
		intersection: ctypes.POINTER(sfIntRect)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfIntRect_intersects(rect1, rect2, intersection)


Loader.GRAPHICS.sfFloatRect_getPosition.restype = sfVector2f
Loader.GRAPHICS.sfFloatRect_getPosition.argtypes = [ctypes.POINTER(sfFloatRect)]

def sfFloatRect_getPosition(rect):	
	'''
	Args:
		rect: ctypes.POINTER(sfFloatRect)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfFloatRect_getPosition(rect)


Loader.GRAPHICS.sfIntRect_getPosition.restype = sfVector2i
Loader.GRAPHICS.sfIntRect_getPosition.argtypes = [ctypes.POINTER(sfIntRect)]

def sfIntRect_getPosition(rect):	
	'''
	Args:
		rect: ctypes.POINTER(sfIntRect)
	Returns:
		sfVector2i
	'''
	return Loader.GRAPHICS.sfIntRect_getPosition(rect)


Loader.GRAPHICS.sfFloatRect_getSize.restype = sfVector2f
Loader.GRAPHICS.sfFloatRect_getSize.argtypes = [ctypes.POINTER(sfFloatRect)]

def sfFloatRect_getSize(rect):	
	'''
	Args:
		rect: ctypes.POINTER(sfFloatRect)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfFloatRect_getSize(rect)


Loader.GRAPHICS.sfIntRect_getSize.restype = sfVector2i
Loader.GRAPHICS.sfIntRect_getSize.argtypes = [ctypes.POINTER(sfIntRect)]

def sfIntRect_getSize(rect):	
	'''
	Args:
		rect: ctypes.POINTER(sfIntRect)
	Returns:
		sfVector2i
	'''
	return Loader.GRAPHICS.sfIntRect_getSize(rect)


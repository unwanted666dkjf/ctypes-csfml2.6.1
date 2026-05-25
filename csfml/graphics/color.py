import ctypes

from ..loader import Loader


class sfColor(ctypes.Structure):
	_fields_ = [
		('r', ctypes.c_uint8),
		('g', ctypes.c_uint8),
		('b', ctypes.c_uint8),
		('a', ctypes.c_uint8),
	]


Loader.GRAPHICS.sfColor_fromRGB.restype = sfColor
Loader.GRAPHICS.sfColor_fromRGB.argtypes = [ctypes.c_uint8, ctypes.c_uint8, ctypes.c_uint8]

def sfColor_fromRGB(red, green, blue):	
	'''
	Args:
		red: ctypes.c_uint8
		green: ctypes.c_uint8
		blue: ctypes.c_uint8
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfColor_fromRGB(red, green, blue)


Loader.GRAPHICS.sfColor_fromRGBA.restype = sfColor
Loader.GRAPHICS.sfColor_fromRGBA.argtypes = [ctypes.c_uint8, ctypes.c_uint8, ctypes.c_uint8, ctypes.c_uint8]

def sfColor_fromRGBA(red, green, blue, alpha):	
	'''
	Args:
		red: ctypes.c_uint8
		green: ctypes.c_uint8
		blue: ctypes.c_uint8
		alpha: ctypes.c_uint8
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfColor_fromRGBA(red, green, blue, alpha)


Loader.GRAPHICS.sfColor_fromInteger.restype = sfColor
Loader.GRAPHICS.sfColor_fromInteger.argtypes = [ctypes.c_uint32]

def sfColor_fromInteger(color):	
	'''
	Args:
		color: ctypes.c_uint32
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfColor_fromInteger(color)


Loader.GRAPHICS.sfColor_toInteger.restype = ctypes.c_uint32
Loader.GRAPHICS.sfColor_toInteger.argtypes = [sfColor]

def sfColor_toInteger(color):	
	'''
	Args:
		color: sfColor
	Returns:
		ctypes.c_uint32
	'''
	return Loader.GRAPHICS.sfColor_toInteger(color)


Loader.GRAPHICS.sfColor_add.restype = sfColor
Loader.GRAPHICS.sfColor_add.argtypes = [sfColor, sfColor]

def sfColor_add(color1, color2):	
	'''
	Args:
		color1: sfColor
		color2: sfColor
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfColor_add(color1, color2)


Loader.GRAPHICS.sfColor_subtract.restype = sfColor
Loader.GRAPHICS.sfColor_subtract.argtypes = [sfColor, sfColor]

def sfColor_subtract(color1, color2):	
	'''
	Args:
		color1: sfColor
		color2: sfColor
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfColor_subtract(color1, color2)


Loader.GRAPHICS.sfColor_modulate.restype = sfColor
Loader.GRAPHICS.sfColor_modulate.argtypes = [sfColor, sfColor]

def sfColor_modulate(color1, color2):	
	'''
	Args:
		color1: sfColor
		color2: sfColor
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfColor_modulate(color1, color2)


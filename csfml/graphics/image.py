import ctypes

from .types import sfImage
from .color import sfColor
from .rect import sfIntRect

from ..loader import Loader

from ..system.types import sfBuffer
from ..system.vector2 import sfVector2u


Loader.GRAPHICS.sfImage_create.restype = ctypes.POINTER(sfImage)
Loader.GRAPHICS.sfImage_create.argtypes = [ctypes.c_uint, ctypes.c_uint]

def sfImage_create(width, height):	
	'''
	Args:
		width: ctypes.c_uint
		height: ctypes.c_uint
	Returns:
		ctypes.POINTER(sfImage)
	'''
	return Loader.GRAPHICS.sfImage_create(width, height)


Loader.GRAPHICS.sfImage_createFromColor.restype = ctypes.POINTER(sfImage)
Loader.GRAPHICS.sfImage_createFromColor.argtypes = [ctypes.c_uint, ctypes.c_uint, sfColor]

def sfImage_createFromColor(width, height, color):	
	'''
	Args:
		width: ctypes.c_uint
		height: ctypes.c_uint
		color: sfColor
	Returns:
		ctypes.POINTER(sfImage)
	'''
	return Loader.GRAPHICS.sfImage_createFromColor(width, height, color)


Loader.GRAPHICS.sfImage_createFromPixels.restype = ctypes.POINTER(sfImage)
Loader.GRAPHICS.sfImage_createFromPixels.argtypes = [ctypes.c_uint, ctypes.c_uint, ctypes.POINTER(ctypes.c_uint8)]

def sfImage_createFromPixels(width, height, pixels):	
	'''
	Args:
		width: ctypes.c_uint
		height: ctypes.c_uint
		pixels: ctypes.POINTER(ctypes.c_uint8)
	Returns:
		ctypes.POINTER(sfImage)
	'''
	return Loader.GRAPHICS.sfImage_createFromPixels(width, height, pixels)


Loader.GRAPHICS.sfImage_createFromFile.restype = ctypes.POINTER(sfImage)
Loader.GRAPHICS.sfImage_createFromFile.argtypes = [ctypes.c_char_p]

def sfImage_createFromFile(filename):	
	'''
	Args:
		filename: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfImage)
	'''
	return Loader.GRAPHICS.sfImage_createFromFile(filename)


Loader.GRAPHICS.sfImage_createFromMemory.restype = ctypes.POINTER(sfImage)
Loader.GRAPHICS.sfImage_createFromMemory.argtypes = [ctypes.c_void_p, ctypes.c_ulonglong]

def sfImage_createFromMemory(data, size):	
	'''
	Args:
		data: ctypes.c_void_p
		size: ctypes.c_ulonglong
	Returns:
		ctypes.POINTER(sfImage)
	'''
	return Loader.GRAPHICS.sfImage_createFromMemory(data, size)


Loader.GRAPHICS.sfImage_copy.restype = ctypes.POINTER(sfImage)
Loader.GRAPHICS.sfImage_copy.argtypes = [ctypes.POINTER(sfImage)]

def sfImage_copy(image):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
	Returns:
		ctypes.POINTER(sfImage)
	'''
	return Loader.GRAPHICS.sfImage_copy(image)


Loader.GRAPHICS.sfImage_destroy.restype = None
Loader.GRAPHICS.sfImage_destroy.argtypes = [ctypes.POINTER(sfImage)]

def sfImage_destroy(image):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfImage_destroy(image)


Loader.GRAPHICS.sfImage_saveToFile.restype = ctypes.c_int
Loader.GRAPHICS.sfImage_saveToFile.argtypes = [ctypes.POINTER(sfImage), ctypes.c_char_p]

def sfImage_saveToFile(image, filename):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
		filename: ctypes.c_char_p
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfImage_saveToFile(image, filename)


Loader.GRAPHICS.sfImage_saveToMemory.restype = ctypes.c_int
Loader.GRAPHICS.sfImage_saveToMemory.argtypes = [ctypes.POINTER(sfImage), ctypes.POINTER(sfBuffer), ctypes.c_char_p]

def sfImage_saveToMemory(image, output, format):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
		output: ctypes.POINTER(sfBuffer)
		format: ctypes.c_char_p
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfImage_saveToMemory(image, output, format)


Loader.GRAPHICS.sfImage_getSize.restype = sfVector2u
Loader.GRAPHICS.sfImage_getSize.argtypes = [ctypes.POINTER(sfImage)]

def sfImage_getSize(image):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
	Returns:
		sfVector2u
	'''
	return Loader.GRAPHICS.sfImage_getSize(image)


Loader.GRAPHICS.sfImage_createMaskFromColor.restype = None
Loader.GRAPHICS.sfImage_createMaskFromColor.argtypes = [ctypes.POINTER(sfImage), sfColor, ctypes.c_uint8]

def sfImage_createMaskFromColor(image, color, alpha):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
		color: sfColor
		alpha: ctypes.c_uint8
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfImage_createMaskFromColor(image, color, alpha)


Loader.GRAPHICS.sfImage_copyImage.restype = None
Loader.GRAPHICS.sfImage_copyImage.argtypes = [ctypes.POINTER(sfImage), ctypes.POINTER(sfImage), ctypes.c_uint, ctypes.c_uint, sfIntRect, ctypes.c_int]

def sfImage_copyImage(image, source, destX, destY, sourceRect, applyAlpha):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
		source: ctypes.POINTER(sfImage)
		destX: ctypes.c_uint
		destY: ctypes.c_uint
		sourceRect: sfIntRect
		applyAlpha: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfImage_copyImage(image, source, destX, destY, sourceRect, applyAlpha)


Loader.GRAPHICS.sfImage_setPixel.restype = None
Loader.GRAPHICS.sfImage_setPixel.argtypes = [ctypes.POINTER(sfImage), ctypes.c_uint, ctypes.c_uint, sfColor]

def sfImage_setPixel(image, x, y, color):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
		x: ctypes.c_uint
		y: ctypes.c_uint
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfImage_setPixel(image, x, y, color)


Loader.GRAPHICS.sfImage_getPixel.restype = sfColor
Loader.GRAPHICS.sfImage_getPixel.argtypes = [ctypes.POINTER(sfImage), ctypes.c_uint, ctypes.c_uint]

def sfImage_getPixel(image, x, y):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
		x: ctypes.c_uint
		y: ctypes.c_uint
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfImage_getPixel(image, x, y)


Loader.GRAPHICS.sfImage_getPixelsPtr.restype = ctypes.POINTER(ctypes.c_uint8)
Loader.GRAPHICS.sfImage_getPixelsPtr.argtypes = [ctypes.POINTER(sfImage)]

def sfImage_getPixelsPtr(image):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
	Returns:
		ctypes.POINTER(ctypes.c_uint8)
	'''
	return Loader.GRAPHICS.sfImage_getPixelsPtr(image)


Loader.GRAPHICS.sfImage_flipHorizontally.restype = None
Loader.GRAPHICS.sfImage_flipHorizontally.argtypes = [ctypes.POINTER(sfImage)]

def sfImage_flipHorizontally(image):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfImage_flipHorizontally(image)


Loader.GRAPHICS.sfImage_flipVertically.restype = None
Loader.GRAPHICS.sfImage_flipVertically.argtypes = [ctypes.POINTER(sfImage)]

def sfImage_flipVertically(image):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfImage_flipVertically(image)


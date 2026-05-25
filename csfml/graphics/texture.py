import ctypes

from .rect import sfIntRect
from .types import (
	sfRenderWindow,
	sfTexture,
	sfImage
)

from ..loader import Loader
from ..window.types import sfWindow
from ..system.vector2 import sfVector2u


class sfTextureCoordinateType:
	sfTextureNormalized  = 0  # sfTexture coordinates in range [0 .. 1].
	sfTexturePixels      = 1  # sfTexture coordinates in range [0 .. size].


Loader.GRAPHICS.sfTexture_create.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfTexture_create.argtypes = [ctypes.c_uint, ctypes.c_uint]

def sfTexture_create(width, height):	
	'''
	Args:
		width: ctypes.c_uint
		height: ctypes.c_uint
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfTexture_create(width, height)


Loader.GRAPHICS.sfTexture_createFromFile.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfTexture_createFromFile.argtypes = [ctypes.c_char_p, ctypes.POINTER(sfIntRect)]

def sfTexture_createFromFile(filename, area):	
	'''
	Args:
		filename: ctypes.c_char_p
		area: ctypes.POINTER(sfIntRect)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfTexture_createFromFile(filename, area)


Loader.GRAPHICS.sfTexture_createSrgbFromFile.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfTexture_createSrgbFromFile.argtypes = [ctypes.c_char_p, ctypes.POINTER(sfIntRect)]

def sfTexture_createSrgbFromFile(filename, area):	
	'''
	Args:
		filename: ctypes.c_char_p
		area: ctypes.POINTER(sfIntRect)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfTexture_createSrgbFromFile(filename, area)


Loader.GRAPHICS.sfTexture_createFromMemory.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfTexture_createFromMemory.argtypes = [ctypes.c_void_p, ctypes.c_ulonglong, ctypes.POINTER(sfIntRect)]

def sfTexture_createFromMemory(data, sizeInBytes, area):	
	'''
	Args:
		data: ctypes.c_void_p
		sizeInBytes: ctypes.c_ulonglong
		area: ctypes.POINTER(sfIntRect)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfTexture_createFromMemory(data, sizeInBytes, area)


Loader.GRAPHICS.sfTexture_createSrgbFromMemory.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfTexture_createSrgbFromMemory.argtypes = [ctypes.c_void_p, ctypes.c_ulonglong, ctypes.POINTER(sfIntRect)]

def sfTexture_createSrgbFromMemory(data, sizeInBytes, area):	
	'''
	Args:
		data: ctypes.c_void_p
		sizeInBytes: ctypes.c_ulonglong
		area: ctypes.POINTER(sfIntRect)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfTexture_createSrgbFromMemory(data, sizeInBytes, area)


Loader.GRAPHICS.sfTexture_createFromImage.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfTexture_createFromImage.argtypes = [ctypes.POINTER(sfImage), ctypes.POINTER(sfIntRect)]

def sfTexture_createFromImage(image, area):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
		area: ctypes.POINTER(sfIntRect)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfTexture_createFromImage(image, area)


Loader.GRAPHICS.sfTexture_createSrgbFromImage.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfTexture_createSrgbFromImage.argtypes = [ctypes.POINTER(sfImage), ctypes.POINTER(sfIntRect)]

def sfTexture_createSrgbFromImage(image, area):	
	'''
	Args:
		image: ctypes.POINTER(sfImage)
		area: ctypes.POINTER(sfIntRect)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfTexture_createSrgbFromImage(image, area)


Loader.GRAPHICS.sfTexture_copy.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfTexture_copy.argtypes = [ctypes.POINTER(sfTexture)]

def sfTexture_copy(texture):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfTexture_copy(texture)


Loader.GRAPHICS.sfTexture_destroy.restype = None
Loader.GRAPHICS.sfTexture_destroy.argtypes = [ctypes.POINTER(sfTexture)]

def sfTexture_destroy(texture):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTexture_destroy(texture)


Loader.GRAPHICS.sfTexture_getSize.restype = sfVector2u
Loader.GRAPHICS.sfTexture_getSize.argtypes = [ctypes.POINTER(sfTexture)]

def sfTexture_getSize(texture):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
	Returns:
		sfVector2u
	'''
	return Loader.GRAPHICS.sfTexture_getSize(texture)


Loader.GRAPHICS.sfTexture_copyToImage.restype = ctypes.POINTER(sfImage)
Loader.GRAPHICS.sfTexture_copyToImage.argtypes = [ctypes.POINTER(sfTexture)]

def sfTexture_copyToImage(texture):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
	Returns:
		ctypes.POINTER(sfImage)
	'''
	return Loader.GRAPHICS.sfTexture_copyToImage(texture)


Loader.GRAPHICS.sfTexture_updateFromPixels.restype = None
Loader.GRAPHICS.sfTexture_updateFromPixels.argtypes = [ctypes.POINTER(sfTexture), ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint, ctypes.c_uint, ctypes.c_uint, ctypes.c_uint]

def sfTexture_updateFromPixels(texture, pixels, width, height, x, y):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
		pixels: ctypes.POINTER(ctypes.c_uint8)
		width: ctypes.c_uint
		height: ctypes.c_uint
		x: ctypes.c_uint
		y: ctypes.c_uint
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTexture_updateFromPixels(texture, pixels, width, height, x, y)


Loader.GRAPHICS.sfTexture_updateFromTexture.restype = None
Loader.GRAPHICS.sfTexture_updateFromTexture.argtypes = [ctypes.POINTER(sfTexture), ctypes.POINTER(sfTexture), ctypes.c_uint, ctypes.c_uint]

def sfTexture_updateFromTexture(destination, source, x, y):	
	'''
	Args:
		destination: ctypes.POINTER(sfTexture)
		source: ctypes.POINTER(sfTexture)
		x: ctypes.c_uint
		y: ctypes.c_uint
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTexture_updateFromTexture(destination, source, x, y)


Loader.GRAPHICS.sfTexture_updateFromImage.restype = None
Loader.GRAPHICS.sfTexture_updateFromImage.argtypes = [ctypes.POINTER(sfTexture), ctypes.POINTER(sfImage), ctypes.c_uint, ctypes.c_uint]

def sfTexture_updateFromImage(texture, image, x, y):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
		image: ctypes.POINTER(sfImage)
		x: ctypes.c_uint
		y: ctypes.c_uint
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTexture_updateFromImage(texture, image, x, y)


Loader.GRAPHICS.sfTexture_updateFromWindow.restype = None
Loader.GRAPHICS.sfTexture_updateFromWindow.argtypes = [ctypes.POINTER(sfTexture), ctypes.POINTER(sfWindow), ctypes.c_uint, ctypes.c_uint]

def sfTexture_updateFromWindow(texture, window, x, y):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
		window: ctypes.POINTER(sfWindow)
		x: ctypes.c_uint
		y: ctypes.c_uint
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTexture_updateFromWindow(texture, window, x, y)


Loader.GRAPHICS.sfTexture_updateFromRenderWindow.restype = None
Loader.GRAPHICS.sfTexture_updateFromRenderWindow.argtypes = [ctypes.POINTER(sfTexture), ctypes.POINTER(sfRenderWindow), ctypes.c_uint, ctypes.c_uint]

def sfTexture_updateFromRenderWindow(texture, renderWindow, x, y):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
		renderWindow: ctypes.POINTER(sfRenderWindow)
		x: ctypes.c_uint
		y: ctypes.c_uint
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTexture_updateFromRenderWindow(texture, renderWindow, x, y)


Loader.GRAPHICS.sfTexture_setSmooth.restype = None
Loader.GRAPHICS.sfTexture_setSmooth.argtypes = [ctypes.POINTER(sfTexture), ctypes.c_int]

def sfTexture_setSmooth(texture, smooth):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
		smooth: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTexture_setSmooth(texture, smooth)


Loader.GRAPHICS.sfTexture_isSmooth.restype = ctypes.c_int
Loader.GRAPHICS.sfTexture_isSmooth.argtypes = [ctypes.POINTER(sfTexture)]

def sfTexture_isSmooth(texture):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfTexture_isSmooth(texture)


Loader.GRAPHICS.sfTexture_isSrgb.restype = ctypes.c_int
Loader.GRAPHICS.sfTexture_isSrgb.argtypes = [ctypes.POINTER(sfTexture)]

def sfTexture_isSrgb(texture):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfTexture_isSrgb(texture)


Loader.GRAPHICS.sfTexture_setRepeated.restype = None
Loader.GRAPHICS.sfTexture_setRepeated.argtypes = [ctypes.POINTER(sfTexture), ctypes.c_int]

def sfTexture_setRepeated(texture, repeated):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
		repeated: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTexture_setRepeated(texture, repeated)


Loader.GRAPHICS.sfTexture_isRepeated.restype = ctypes.c_int
Loader.GRAPHICS.sfTexture_isRepeated.argtypes = [ctypes.POINTER(sfTexture)]

def sfTexture_isRepeated(texture):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfTexture_isRepeated(texture)


Loader.GRAPHICS.sfTexture_generateMipmap.restype = ctypes.c_int
Loader.GRAPHICS.sfTexture_generateMipmap.argtypes = [ctypes.POINTER(sfTexture)]

def sfTexture_generateMipmap(texture):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfTexture_generateMipmap(texture)


Loader.GRAPHICS.sfTexture_swap.restype = None
Loader.GRAPHICS.sfTexture_swap.argtypes = [ctypes.POINTER(sfTexture), ctypes.POINTER(sfTexture)]

def sfTexture_swap(left, right):	
	'''
	Args:
		left: ctypes.POINTER(sfTexture)
		right: ctypes.POINTER(sfTexture)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTexture_swap(left, right)


Loader.GRAPHICS.sfTexture_getNativeHandle.restype = ctypes.c_uint
Loader.GRAPHICS.sfTexture_getNativeHandle.argtypes = [ctypes.POINTER(sfTexture)]

def sfTexture_getNativeHandle(texture):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
	Returns:
		ctypes.c_uint
	'''
	return Loader.GRAPHICS.sfTexture_getNativeHandle(texture)


Loader.GRAPHICS.sfTexture_bind.restype = None
Loader.GRAPHICS.sfTexture_bind.argtypes = [ctypes.POINTER(sfTexture), ctypes.c_int]

def sfTexture_bind(texture, type):	
	'''
	Args:
		texture: ctypes.POINTER(sfTexture)
		type: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTexture_bind(texture, type)


Loader.GRAPHICS.sfTexture_getMaximumSize.restype = ctypes.c_uint

def sfTexture_getMaximumSize():	
	'''
	Args:
		void: None
	Returns:
		ctypes.c_uint
	'''
	return Loader.GRAPHICS.sfTexture_getMaximumSize()

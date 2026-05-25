import ctypes

from .types import (
	sfFont,
	sfTexture
)
from .glyph import sfGlyph
from .fontinfo import sfFontInfo

from ..loader import Loader


Loader.GRAPHICS.sfFont_createFromFile.restype = ctypes.POINTER(sfFont)
Loader.GRAPHICS.sfFont_createFromFile.argtypes = [ctypes.c_char_p]

def sfFont_createFromFile(filename):	
	'''
	Args:
		filename: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfFont)
	'''
	return Loader.GRAPHICS.sfFont_createFromFile(filename)


Loader.GRAPHICS.sfFont_createFromMemory.restype = ctypes.POINTER(sfFont)
Loader.GRAPHICS.sfFont_createFromMemory.argtypes = [ctypes.c_void_p, ctypes.c_ulonglong]

def sfFont_createFromMemory(data, sizeInBytes):	
	'''
	Args:
		data: ctypes.c_void_p
		sizeInBytes: ctypes.c_ulonglong
	Returns:
		ctypes.POINTER(sfFont)
	'''
	return Loader.GRAPHICS.sfFont_createFromMemory(data, sizeInBytes)


Loader.GRAPHICS.sfFont_copy.restype = ctypes.POINTER(sfFont)
Loader.GRAPHICS.sfFont_copy.argtypes = [ctypes.POINTER(sfFont)]

def sfFont_copy(font):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
	Returns:
		ctypes.POINTER(sfFont)
	'''
	return Loader.GRAPHICS.sfFont_copy(font)


Loader.GRAPHICS.sfFont_destroy.restype = None
Loader.GRAPHICS.sfFont_destroy.argtypes = [ctypes.POINTER(sfFont)]

def sfFont_destroy(font):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfFont_destroy(font)


Loader.GRAPHICS.sfFont_getGlyph.restype = sfGlyph
Loader.GRAPHICS.sfFont_getGlyph.argtypes = [ctypes.POINTER(sfFont), ctypes.c_uint32, ctypes.c_uint, ctypes.c_int, ctypes.c_float]

def sfFont_getGlyph(font, codePoint, characterSize, bold, outlineThickness):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
		codePoint: ctypes.c_uint32
		characterSize: ctypes.c_uint
		bold: ctypes.c_int
		outlineThickness: ctypes.c_float
	Returns:
		sfGlyph
	'''
	return Loader.GRAPHICS.sfFont_getGlyph(font, codePoint, characterSize, bold, outlineThickness)


Loader.GRAPHICS.sfFont_getKerning.restype = ctypes.c_float
Loader.GRAPHICS.sfFont_getKerning.argtypes = [ctypes.POINTER(sfFont), ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint]

def sfFont_getKerning(font, first, second, characterSize):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
		first: ctypes.c_uint32
		second: ctypes.c_uint32
		characterSize: ctypes.c_uint
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfFont_getKerning(font, first, second, characterSize)


Loader.GRAPHICS.sfFont_getBoldKerning.restype = ctypes.c_float
Loader.GRAPHICS.sfFont_getBoldKerning.argtypes = [ctypes.POINTER(sfFont), ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint]

def sfFont_getBoldKerning(font, first, second, characterSize):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
		first: ctypes.c_uint32
		second: ctypes.c_uint32
		characterSize: ctypes.c_uint
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfFont_getBoldKerning(font, first, second, characterSize)


Loader.GRAPHICS.sfFont_getLineSpacing.restype = ctypes.c_float
Loader.GRAPHICS.sfFont_getLineSpacing.argtypes = [ctypes.POINTER(sfFont), ctypes.c_uint]

def sfFont_getLineSpacing(font, characterSize):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
		characterSize: ctypes.c_uint
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfFont_getLineSpacing(font, characterSize)


Loader.GRAPHICS.sfFont_getUnderlinePosition.restype = ctypes.c_float
Loader.GRAPHICS.sfFont_getUnderlinePosition.argtypes = [ctypes.POINTER(sfFont), ctypes.c_uint]

def sfFont_getUnderlinePosition(font, characterSize):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
		characterSize: ctypes.c_uint
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfFont_getUnderlinePosition(font, characterSize)


Loader.GRAPHICS.sfFont_getUnderlineThickness.restype = ctypes.c_float
Loader.GRAPHICS.sfFont_getUnderlineThickness.argtypes = [ctypes.POINTER(sfFont), ctypes.c_uint]

def sfFont_getUnderlineThickness(font, characterSize):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
		characterSize: ctypes.c_uint
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfFont_getUnderlineThickness(font, characterSize)


Loader.GRAPHICS.sfFont_getTexture.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfFont_getTexture.argtypes = [ctypes.POINTER(sfFont), ctypes.c_uint]

def sfFont_getTexture(font, characterSize):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
		characterSize: ctypes.c_uint
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfFont_getTexture(font, characterSize)


Loader.GRAPHICS.sfFont_setSmooth.restype = None
Loader.GRAPHICS.sfFont_setSmooth.argtypes = [ctypes.POINTER(sfFont), ctypes.c_int]

def sfFont_setSmooth(font, smooth):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
		smooth: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfFont_setSmooth(font, smooth)


Loader.GRAPHICS.sfFont_isSmooth.restype = ctypes.c_int
Loader.GRAPHICS.sfFont_isSmooth.argtypes = [ctypes.POINTER(sfFont)]

def sfFont_isSmooth(font):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfFont_isSmooth(font)


Loader.GRAPHICS.sfFont_getInfo.restype = sfFontInfo
Loader.GRAPHICS.sfFont_getInfo.argtypes = [ctypes.POINTER(sfFont)]

def sfFont_getInfo(font):	
	'''
	Args:
		font: ctypes.POINTER(sfFont)
	Returns:
		sfFontInfo
	'''
	return Loader.GRAPHICS.sfFont_getInfo(font)


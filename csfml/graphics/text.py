import ctypes

from .types import (
	sfText,
	sfFont
)
from .color import sfColor
from .rect import sfFloatRect
from .transform import sfTransform

from ..loader import Loader
from ..system.vector2 import sfVector2f


class sfTextStyle:
	sfTextRegular       = 0          # Regular characters, no style
	sfTextBold          = 1 << 0     # Bold characters
	sfTextItalic        = 1 << 1     # Italic characters
	sfTextUnderlined    = 1 << 2     # Underlined characters
	sfTextStrikeThrough = 1 << 3     # Strike through characters


Loader.GRAPHICS.sfText_create.restype = ctypes.POINTER(sfText)

def sfText_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfText)
	'''
	return Loader.GRAPHICS.sfText_create()


Loader.GRAPHICS.sfText_copy.restype = ctypes.POINTER(sfText)
Loader.GRAPHICS.sfText_copy.argtypes = [ctypes.POINTER(sfText)]

def sfText_copy(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		ctypes.POINTER(sfText)
	'''
	return Loader.GRAPHICS.sfText_copy(text)


Loader.GRAPHICS.sfText_destroy.restype = None
Loader.GRAPHICS.sfText_destroy.argtypes = [ctypes.POINTER(sfText)]

def sfText_destroy(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_destroy(text)


Loader.GRAPHICS.sfText_setPosition.restype = None
Loader.GRAPHICS.sfText_setPosition.argtypes = [ctypes.POINTER(sfText), sfVector2f]

def sfText_setPosition(text, position):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		position: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setPosition(text, position)


Loader.GRAPHICS.sfText_setRotation.restype = None
Loader.GRAPHICS.sfText_setRotation.argtypes = [ctypes.POINTER(sfText), ctypes.c_float]

def sfText_setRotation(text, angle):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setRotation(text, angle)


Loader.GRAPHICS.sfText_setScale.restype = None
Loader.GRAPHICS.sfText_setScale.argtypes = [ctypes.POINTER(sfText), sfVector2f]

def sfText_setScale(text, scale):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		scale: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setScale(text, scale)


Loader.GRAPHICS.sfText_setOrigin.restype = None
Loader.GRAPHICS.sfText_setOrigin.argtypes = [ctypes.POINTER(sfText), sfVector2f]

def sfText_setOrigin(text, origin):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		origin: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setOrigin(text, origin)


Loader.GRAPHICS.sfText_getPosition.restype = sfVector2f
Loader.GRAPHICS.sfText_getPosition.argtypes = [ctypes.POINTER(sfText)]

def sfText_getPosition(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfText_getPosition(text)


Loader.GRAPHICS.sfText_getRotation.restype = ctypes.c_float
Loader.GRAPHICS.sfText_getRotation.argtypes = [ctypes.POINTER(sfText)]

def sfText_getRotation(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfText_getRotation(text)


Loader.GRAPHICS.sfText_getScale.restype = sfVector2f
Loader.GRAPHICS.sfText_getScale.argtypes = [ctypes.POINTER(sfText)]

def sfText_getScale(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfText_getScale(text)


Loader.GRAPHICS.sfText_getOrigin.restype = sfVector2f
Loader.GRAPHICS.sfText_getOrigin.argtypes = [ctypes.POINTER(sfText)]

def sfText_getOrigin(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfText_getOrigin(text)


Loader.GRAPHICS.sfText_move.restype = None
Loader.GRAPHICS.sfText_move.argtypes = [ctypes.POINTER(sfText), sfVector2f]

def sfText_move(text, offset):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		offset: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_move(text, offset)


Loader.GRAPHICS.sfText_rotate.restype = None
Loader.GRAPHICS.sfText_rotate.argtypes = [ctypes.POINTER(sfText), ctypes.c_float]

def sfText_rotate(text, angle):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_rotate(text, angle)


Loader.GRAPHICS.sfText_scale.restype = None
Loader.GRAPHICS.sfText_scale.argtypes = [ctypes.POINTER(sfText), sfVector2f]

def sfText_scale(text, factors):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		factors: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_scale(text, factors)


Loader.GRAPHICS.sfText_getTransform.restype = sfTransform
Loader.GRAPHICS.sfText_getTransform.argtypes = [ctypes.POINTER(sfText)]

def sfText_getTransform(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfText_getTransform(text)


Loader.GRAPHICS.sfText_getInverseTransform.restype = sfTransform
Loader.GRAPHICS.sfText_getInverseTransform.argtypes = [ctypes.POINTER(sfText)]

def sfText_getInverseTransform(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfText_getInverseTransform(text)


Loader.GRAPHICS.sfText_setString.restype = None
Loader.GRAPHICS.sfText_setString.argtypes = [ctypes.POINTER(sfText), ctypes.c_char_p]

def sfText_setString(text, string):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		string: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setString(text, string)


Loader.GRAPHICS.sfText_setUnicodeString.restype = None
Loader.GRAPHICS.sfText_setUnicodeString.argtypes = [ctypes.POINTER(sfText), ctypes.POINTER(ctypes.c_uint32)]

def sfText_setUnicodeString(text, string):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		string: ctypes.POINTER(ctypes.c_uint32)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setUnicodeString(text, string)


Loader.GRAPHICS.sfText_setFont.restype = None
Loader.GRAPHICS.sfText_setFont.argtypes = [ctypes.POINTER(sfText), ctypes.POINTER(sfFont)]

def sfText_setFont(text, font):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		font: ctypes.POINTER(sfFont)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setFont(text, font)


Loader.GRAPHICS.sfText_setCharacterSize.restype = None
Loader.GRAPHICS.sfText_setCharacterSize.argtypes = [ctypes.POINTER(sfText), ctypes.c_uint]

def sfText_setCharacterSize(text, size):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		size: ctypes.c_uint
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setCharacterSize(text, size)


Loader.GRAPHICS.sfText_setLineSpacing.restype = None
Loader.GRAPHICS.sfText_setLineSpacing.argtypes = [ctypes.POINTER(sfText), ctypes.c_float]

def sfText_setLineSpacing(text, spacingFactor):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		spacingFactor: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setLineSpacing(text, spacingFactor)


Loader.GRAPHICS.sfText_setLetterSpacing.restype = None
Loader.GRAPHICS.sfText_setLetterSpacing.argtypes = [ctypes.POINTER(sfText), ctypes.c_float]

def sfText_setLetterSpacing(text, spacingFactor):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		spacingFactor: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setLetterSpacing(text, spacingFactor)


Loader.GRAPHICS.sfText_setStyle.restype = None
Loader.GRAPHICS.sfText_setStyle.argtypes = [ctypes.POINTER(sfText), ctypes.c_uint32]

def sfText_setStyle(text, style):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		style: ctypes.c_uint32
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setStyle(text, style)


Loader.GRAPHICS.sfText_setColor.restype = None
Loader.GRAPHICS.sfText_setColor.argtypes = [ctypes.POINTER(sfText), sfColor]

def sfText_setColor(text, color):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setColor(text, color)


Loader.GRAPHICS.sfText_setFillColor.restype = None
Loader.GRAPHICS.sfText_setFillColor.argtypes = [ctypes.POINTER(sfText), sfColor]

def sfText_setFillColor(text, color):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setFillColor(text, color)


Loader.GRAPHICS.sfText_setOutlineColor.restype = None
Loader.GRAPHICS.sfText_setOutlineColor.argtypes = [ctypes.POINTER(sfText), sfColor]

def sfText_setOutlineColor(text, color):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setOutlineColor(text, color)


Loader.GRAPHICS.sfText_setOutlineThickness.restype = None
Loader.GRAPHICS.sfText_setOutlineThickness.argtypes = [ctypes.POINTER(sfText), ctypes.c_float]

def sfText_setOutlineThickness(text, thickness):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		thickness: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfText_setOutlineThickness(text, thickness)


Loader.GRAPHICS.sfText_getString.restype = ctypes.c_char_p
Loader.GRAPHICS.sfText_getString.argtypes = [ctypes.POINTER(sfText)]

def sfText_getString(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		ctypes.c_char_p
	'''
	return Loader.GRAPHICS.sfText_getString(text)


Loader.GRAPHICS.sfText_getUnicodeString.restype = ctypes.POINTER(ctypes.c_uint32)
Loader.GRAPHICS.sfText_getUnicodeString.argtypes = [ctypes.POINTER(sfText)]

def sfText_getUnicodeString(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		ctypes.POINTER(ctypes.c_uint32)
	'''
	return Loader.GRAPHICS.sfText_getUnicodeString(text)


Loader.GRAPHICS.sfText_getFont.restype = ctypes.POINTER(sfFont)
Loader.GRAPHICS.sfText_getFont.argtypes = [ctypes.POINTER(sfText)]

def sfText_getFont(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		ctypes.POINTER(sfFont)
	'''
	return Loader.GRAPHICS.sfText_getFont(text)


Loader.GRAPHICS.sfText_getCharacterSize.restype = ctypes.c_uint
Loader.GRAPHICS.sfText_getCharacterSize.argtypes = [ctypes.POINTER(sfText)]

def sfText_getCharacterSize(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		ctypes.c_uint
	'''
	return Loader.GRAPHICS.sfText_getCharacterSize(text)


Loader.GRAPHICS.sfText_getLetterSpacing.restype = ctypes.c_float
Loader.GRAPHICS.sfText_getLetterSpacing.argtypes = [ctypes.POINTER(sfText)]

def sfText_getLetterSpacing(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfText_getLetterSpacing(text)


Loader.GRAPHICS.sfText_getLineSpacing.restype = ctypes.c_float
Loader.GRAPHICS.sfText_getLineSpacing.argtypes = [ctypes.POINTER(sfText)]

def sfText_getLineSpacing(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfText_getLineSpacing(text)


Loader.GRAPHICS.sfText_getStyle.restype = ctypes.c_uint32
Loader.GRAPHICS.sfText_getStyle.argtypes = [ctypes.POINTER(sfText)]

def sfText_getStyle(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		ctypes.c_uint32
	'''
	return Loader.GRAPHICS.sfText_getStyle(text)


Loader.GRAPHICS.sfText_getColor.restype = sfColor
Loader.GRAPHICS.sfText_getColor.argtypes = [ctypes.POINTER(sfText)]

def sfText_getColor(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfText_getColor(text)


Loader.GRAPHICS.sfText_getFillColor.restype = sfColor
Loader.GRAPHICS.sfText_getFillColor.argtypes = [ctypes.POINTER(sfText)]

def sfText_getFillColor(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfText_getFillColor(text)


Loader.GRAPHICS.sfText_getOutlineColor.restype = sfColor
Loader.GRAPHICS.sfText_getOutlineColor.argtypes = [ctypes.POINTER(sfText)]

def sfText_getOutlineColor(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfText_getOutlineColor(text)


Loader.GRAPHICS.sfText_getOutlineThickness.restype = ctypes.c_float
Loader.GRAPHICS.sfText_getOutlineThickness.argtypes = [ctypes.POINTER(sfText)]

def sfText_getOutlineThickness(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfText_getOutlineThickness(text)


Loader.GRAPHICS.sfText_findCharacterPos.restype = sfVector2f
Loader.GRAPHICS.sfText_findCharacterPos.argtypes = [ctypes.POINTER(sfText), ctypes.c_ulonglong]

def sfText_findCharacterPos(text, index):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
		index: ctypes.c_ulonglong
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfText_findCharacterPos(text, index)


Loader.GRAPHICS.sfText_getLocalBounds.restype = sfFloatRect
Loader.GRAPHICS.sfText_getLocalBounds.argtypes = [ctypes.POINTER(sfText)]

def sfText_getLocalBounds(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfText_getLocalBounds(text)


Loader.GRAPHICS.sfText_getGlobalBounds.restype = sfFloatRect
Loader.GRAPHICS.sfText_getGlobalBounds.argtypes = [ctypes.POINTER(sfText)]

def sfText_getGlobalBounds(text):	
	'''
	Args:
		text: ctypes.POINTER(sfText)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfText_getGlobalBounds(text)


import ctypes

from .types import (
	sfRectangleShape,
	sfTexture
)
from .transform import sfTransform
from .color import sfColor
from .rect import (
	sfIntRect,
	sfFloatRect
)

from ..loader import Loader
from ..system.vector2 import sfVector2f


Loader.GRAPHICS.sfRectangleShape_create.restype = ctypes.POINTER(sfRectangleShape)

def sfRectangleShape_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfRectangleShape)
	'''
	return Loader.GRAPHICS.sfRectangleShape_create()


Loader.GRAPHICS.sfRectangleShape_copy.restype = ctypes.POINTER(sfRectangleShape)
Loader.GRAPHICS.sfRectangleShape_copy.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_copy(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		ctypes.POINTER(sfRectangleShape)
	'''
	return Loader.GRAPHICS.sfRectangleShape_copy(shape)


Loader.GRAPHICS.sfRectangleShape_destroy.restype = None
Loader.GRAPHICS.sfRectangleShape_destroy.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_destroy(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_destroy(shape)


Loader.GRAPHICS.sfRectangleShape_setPosition.restype = None
Loader.GRAPHICS.sfRectangleShape_setPosition.argtypes = [ctypes.POINTER(sfRectangleShape), sfVector2f]

def sfRectangleShape_setPosition(shape, position):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		position: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_setPosition(shape, position)


Loader.GRAPHICS.sfRectangleShape_setRotation.restype = None
Loader.GRAPHICS.sfRectangleShape_setRotation.argtypes = [ctypes.POINTER(sfRectangleShape), ctypes.c_float]

def sfRectangleShape_setRotation(shape, angle):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_setRotation(shape, angle)


Loader.GRAPHICS.sfRectangleShape_setScale.restype = None
Loader.GRAPHICS.sfRectangleShape_setScale.argtypes = [ctypes.POINTER(sfRectangleShape), sfVector2f]

def sfRectangleShape_setScale(shape, scale):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		scale: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_setScale(shape, scale)


Loader.GRAPHICS.sfRectangleShape_setOrigin.restype = None
Loader.GRAPHICS.sfRectangleShape_setOrigin.argtypes = [ctypes.POINTER(sfRectangleShape), sfVector2f]

def sfRectangleShape_setOrigin(shape, origin):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		origin: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_setOrigin(shape, origin)


Loader.GRAPHICS.sfRectangleShape_getPosition.restype = sfVector2f
Loader.GRAPHICS.sfRectangleShape_getPosition.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getPosition(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfRectangleShape_getPosition(shape)


Loader.GRAPHICS.sfRectangleShape_getRotation.restype = ctypes.c_float
Loader.GRAPHICS.sfRectangleShape_getRotation.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getRotation(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfRectangleShape_getRotation(shape)


Loader.GRAPHICS.sfRectangleShape_getScale.restype = sfVector2f
Loader.GRAPHICS.sfRectangleShape_getScale.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getScale(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfRectangleShape_getScale(shape)


Loader.GRAPHICS.sfRectangleShape_getOrigin.restype = sfVector2f
Loader.GRAPHICS.sfRectangleShape_getOrigin.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getOrigin(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfRectangleShape_getOrigin(shape)


Loader.GRAPHICS.sfRectangleShape_move.restype = None
Loader.GRAPHICS.sfRectangleShape_move.argtypes = [ctypes.POINTER(sfRectangleShape), sfVector2f]

def sfRectangleShape_move(shape, offset):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		offset: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_move(shape, offset)


Loader.GRAPHICS.sfRectangleShape_rotate.restype = None
Loader.GRAPHICS.sfRectangleShape_rotate.argtypes = [ctypes.POINTER(sfRectangleShape), ctypes.c_float]

def sfRectangleShape_rotate(shape, angle):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_rotate(shape, angle)


Loader.GRAPHICS.sfRectangleShape_scale.restype = None
Loader.GRAPHICS.sfRectangleShape_scale.argtypes = [ctypes.POINTER(sfRectangleShape), sfVector2f]

def sfRectangleShape_scale(shape, factors):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		factors: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_scale(shape, factors)


Loader.GRAPHICS.sfRectangleShape_getTransform.restype = sfTransform
Loader.GRAPHICS.sfRectangleShape_getTransform.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getTransform(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfRectangleShape_getTransform(shape)


Loader.GRAPHICS.sfRectangleShape_getInverseTransform.restype = sfTransform
Loader.GRAPHICS.sfRectangleShape_getInverseTransform.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getInverseTransform(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfRectangleShape_getInverseTransform(shape)


Loader.GRAPHICS.sfRectangleShape_setTexture.restype = None
Loader.GRAPHICS.sfRectangleShape_setTexture.argtypes = [ctypes.POINTER(sfRectangleShape), ctypes.POINTER(sfTexture), ctypes.c_int]

def sfRectangleShape_setTexture(shape, texture, resetRect):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		texture: ctypes.POINTER(sfTexture)
		resetRect: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_setTexture(shape, texture, resetRect)


Loader.GRAPHICS.sfRectangleShape_setTextureRect.restype = None
Loader.GRAPHICS.sfRectangleShape_setTextureRect.argtypes = [ctypes.POINTER(sfRectangleShape), sfIntRect]

def sfRectangleShape_setTextureRect(shape, rect):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		rect: sfIntRect
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_setTextureRect(shape, rect)


Loader.GRAPHICS.sfRectangleShape_setFillColor.restype = None
Loader.GRAPHICS.sfRectangleShape_setFillColor.argtypes = [ctypes.POINTER(sfRectangleShape), sfColor]

def sfRectangleShape_setFillColor(shape, color):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_setFillColor(shape, color)


Loader.GRAPHICS.sfRectangleShape_setOutlineColor.restype = None
Loader.GRAPHICS.sfRectangleShape_setOutlineColor.argtypes = [ctypes.POINTER(sfRectangleShape), sfColor]

def sfRectangleShape_setOutlineColor(shape, color):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_setOutlineColor(shape, color)


Loader.GRAPHICS.sfRectangleShape_setOutlineThickness.restype = None
Loader.GRAPHICS.sfRectangleShape_setOutlineThickness.argtypes = [ctypes.POINTER(sfRectangleShape), ctypes.c_float]

def sfRectangleShape_setOutlineThickness(shape, thickness):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		thickness: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_setOutlineThickness(shape, thickness)


Loader.GRAPHICS.sfRectangleShape_getTexture.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfRectangleShape_getTexture.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getTexture(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfRectangleShape_getTexture(shape)


Loader.GRAPHICS.sfRectangleShape_getTextureRect.restype = sfIntRect
Loader.GRAPHICS.sfRectangleShape_getTextureRect.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getTextureRect(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfIntRect
	'''
	return Loader.GRAPHICS.sfRectangleShape_getTextureRect(shape)


Loader.GRAPHICS.sfRectangleShape_getFillColor.restype = sfColor
Loader.GRAPHICS.sfRectangleShape_getFillColor.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getFillColor(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfRectangleShape_getFillColor(shape)


Loader.GRAPHICS.sfRectangleShape_getOutlineColor.restype = sfColor
Loader.GRAPHICS.sfRectangleShape_getOutlineColor.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getOutlineColor(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfRectangleShape_getOutlineColor(shape)


Loader.GRAPHICS.sfRectangleShape_getOutlineThickness.restype = ctypes.c_float
Loader.GRAPHICS.sfRectangleShape_getOutlineThickness.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getOutlineThickness(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfRectangleShape_getOutlineThickness(shape)


Loader.GRAPHICS.sfRectangleShape_getPointCount.restype = ctypes.c_ulonglong
Loader.GRAPHICS.sfRectangleShape_getPointCount.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getPointCount(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		ctypes.c_ulonglong
	'''
	return Loader.GRAPHICS.sfRectangleShape_getPointCount(shape)


Loader.GRAPHICS.sfRectangleShape_getPoint.restype = sfVector2f
Loader.GRAPHICS.sfRectangleShape_getPoint.argtypes = [ctypes.POINTER(sfRectangleShape), ctypes.c_ulonglong]

def sfRectangleShape_getPoint(shape, index):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		index: ctypes.c_ulonglong
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfRectangleShape_getPoint(shape, index)


Loader.GRAPHICS.sfRectangleShape_setSize.restype = None
Loader.GRAPHICS.sfRectangleShape_setSize.argtypes = [ctypes.POINTER(sfRectangleShape), sfVector2f]

def sfRectangleShape_setSize(shape, size):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
		size: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRectangleShape_setSize(shape, size)


Loader.GRAPHICS.sfRectangleShape_getSize.restype = sfVector2f
Loader.GRAPHICS.sfRectangleShape_getSize.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getSize(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfRectangleShape_getSize(shape)


Loader.GRAPHICS.sfRectangleShape_getLocalBounds.restype = sfFloatRect
Loader.GRAPHICS.sfRectangleShape_getLocalBounds.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getLocalBounds(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfRectangleShape_getLocalBounds(shape)


Loader.GRAPHICS.sfRectangleShape_getGlobalBounds.restype = sfFloatRect
Loader.GRAPHICS.sfRectangleShape_getGlobalBounds.argtypes = [ctypes.POINTER(sfRectangleShape)]

def sfRectangleShape_getGlobalBounds(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfRectangleShape)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfRectangleShape_getGlobalBounds(shape)


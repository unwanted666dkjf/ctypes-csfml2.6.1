import ctypes

from .types import (
	sfConvexShape,
	sfTexture
)
from .transform import sfTransform
from .rect import (
	sfIntRect,
	sfFloatRect
)
from .color import sfColor

from ..loader import Loader
from ..system.vector2 import sfVector2f


Loader.GRAPHICS.sfConvexShape_create.restype = ctypes.POINTER(sfConvexShape)

def sfConvexShape_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfConvexShape)
	'''
	return Loader.GRAPHICS.sfConvexShape_create()


Loader.GRAPHICS.sfConvexShape_copy.restype = ctypes.POINTER(sfConvexShape)
Loader.GRAPHICS.sfConvexShape_copy.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_copy(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		ctypes.POINTER(sfConvexShape)
	'''
	return Loader.GRAPHICS.sfConvexShape_copy(shape)


Loader.GRAPHICS.sfConvexShape_destroy.restype = None
Loader.GRAPHICS.sfConvexShape_destroy.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_destroy(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_destroy(shape)


Loader.GRAPHICS.sfConvexShape_setPosition.restype = None
Loader.GRAPHICS.sfConvexShape_setPosition.argtypes = [ctypes.POINTER(sfConvexShape), sfVector2f]

def sfConvexShape_setPosition(shape, position):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		position: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setPosition(shape, position)


Loader.GRAPHICS.sfConvexShape_setRotation.restype = None
Loader.GRAPHICS.sfConvexShape_setRotation.argtypes = [ctypes.POINTER(sfConvexShape), ctypes.c_float]

def sfConvexShape_setRotation(shape, angle):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setRotation(shape, angle)


Loader.GRAPHICS.sfConvexShape_setScale.restype = None
Loader.GRAPHICS.sfConvexShape_setScale.argtypes = [ctypes.POINTER(sfConvexShape), sfVector2f]

def sfConvexShape_setScale(shape, scale):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		scale: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setScale(shape, scale)


Loader.GRAPHICS.sfConvexShape_setOrigin.restype = None
Loader.GRAPHICS.sfConvexShape_setOrigin.argtypes = [ctypes.POINTER(sfConvexShape), sfVector2f]

def sfConvexShape_setOrigin(shape, origin):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		origin: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setOrigin(shape, origin)


Loader.GRAPHICS.sfConvexShape_getPosition.restype = sfVector2f
Loader.GRAPHICS.sfConvexShape_getPosition.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getPosition(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfConvexShape_getPosition(shape)


Loader.GRAPHICS.sfConvexShape_getRotation.restype = ctypes.c_float
Loader.GRAPHICS.sfConvexShape_getRotation.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getRotation(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfConvexShape_getRotation(shape)


Loader.GRAPHICS.sfConvexShape_getScale.restype = sfVector2f
Loader.GRAPHICS.sfConvexShape_getScale.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getScale(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfConvexShape_getScale(shape)


Loader.GRAPHICS.sfConvexShape_getOrigin.restype = sfVector2f
Loader.GRAPHICS.sfConvexShape_getOrigin.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getOrigin(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfConvexShape_getOrigin(shape)


Loader.GRAPHICS.sfConvexShape_move.restype = None
Loader.GRAPHICS.sfConvexShape_move.argtypes = [ctypes.POINTER(sfConvexShape), sfVector2f]

def sfConvexShape_move(shape, offset):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		offset: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_move(shape, offset)


Loader.GRAPHICS.sfConvexShape_rotate.restype = None
Loader.GRAPHICS.sfConvexShape_rotate.argtypes = [ctypes.POINTER(sfConvexShape), ctypes.c_float]

def sfConvexShape_rotate(shape, angle):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_rotate(shape, angle)


Loader.GRAPHICS.sfConvexShape_scale.restype = None
Loader.GRAPHICS.sfConvexShape_scale.argtypes = [ctypes.POINTER(sfConvexShape), sfVector2f]

def sfConvexShape_scale(shape, factors):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		factors: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_scale(shape, factors)


Loader.GRAPHICS.sfConvexShape_getTransform.restype = sfTransform
Loader.GRAPHICS.sfConvexShape_getTransform.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getTransform(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfConvexShape_getTransform(shape)


Loader.GRAPHICS.sfConvexShape_getInverseTransform.restype = sfTransform
Loader.GRAPHICS.sfConvexShape_getInverseTransform.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getInverseTransform(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfConvexShape_getInverseTransform(shape)


Loader.GRAPHICS.sfConvexShape_setTexture.restype = None
Loader.GRAPHICS.sfConvexShape_setTexture.argtypes = [ctypes.POINTER(sfConvexShape), ctypes.POINTER(sfTexture), ctypes.c_int]

def sfConvexShape_setTexture(shape, texture, resetRect):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		texture: ctypes.POINTER(sfTexture)
		resetRect: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setTexture(shape, texture, resetRect)


Loader.GRAPHICS.sfConvexShape_setTextureRect.restype = None
Loader.GRAPHICS.sfConvexShape_setTextureRect.argtypes = [ctypes.POINTER(sfConvexShape), sfIntRect]

def sfConvexShape_setTextureRect(shape, rect):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		rect: sfIntRect
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setTextureRect(shape, rect)


Loader.GRAPHICS.sfConvexShape_setFillColor.restype = None
Loader.GRAPHICS.sfConvexShape_setFillColor.argtypes = [ctypes.POINTER(sfConvexShape), sfColor]

def sfConvexShape_setFillColor(shape, color):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setFillColor(shape, color)


Loader.GRAPHICS.sfConvexShape_setOutlineColor.restype = None
Loader.GRAPHICS.sfConvexShape_setOutlineColor.argtypes = [ctypes.POINTER(sfConvexShape), sfColor]

def sfConvexShape_setOutlineColor(shape, color):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setOutlineColor(shape, color)


Loader.GRAPHICS.sfConvexShape_setOutlineThickness.restype = None
Loader.GRAPHICS.sfConvexShape_setOutlineThickness.argtypes = [ctypes.POINTER(sfConvexShape), ctypes.c_float]

def sfConvexShape_setOutlineThickness(shape, thickness):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		thickness: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setOutlineThickness(shape, thickness)


Loader.GRAPHICS.sfConvexShape_getTexture.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfConvexShape_getTexture.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getTexture(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfConvexShape_getTexture(shape)


Loader.GRAPHICS.sfConvexShape_getTextureRect.restype = sfIntRect
Loader.GRAPHICS.sfConvexShape_getTextureRect.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getTextureRect(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		sfIntRect
	'''
	return Loader.GRAPHICS.sfConvexShape_getTextureRect(shape)


Loader.GRAPHICS.sfConvexShape_getFillColor.restype = sfColor
Loader.GRAPHICS.sfConvexShape_getFillColor.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getFillColor(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfConvexShape_getFillColor(shape)


Loader.GRAPHICS.sfConvexShape_getOutlineColor.restype = sfColor
Loader.GRAPHICS.sfConvexShape_getOutlineColor.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getOutlineColor(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfConvexShape_getOutlineColor(shape)


Loader.GRAPHICS.sfConvexShape_getOutlineThickness.restype = ctypes.c_float
Loader.GRAPHICS.sfConvexShape_getOutlineThickness.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getOutlineThickness(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfConvexShape_getOutlineThickness(shape)


Loader.GRAPHICS.sfConvexShape_getPointCount.restype = ctypes.c_ulonglong
Loader.GRAPHICS.sfConvexShape_getPointCount.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getPointCount(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		ctypes.c_ulonglong
	'''
	return Loader.GRAPHICS.sfConvexShape_getPointCount(shape)


Loader.GRAPHICS.sfConvexShape_getPoint.restype = sfVector2f
Loader.GRAPHICS.sfConvexShape_getPoint.argtypes = [ctypes.POINTER(sfConvexShape), ctypes.c_ulonglong]

def sfConvexShape_getPoint(shape, index):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		index: ctypes.c_ulonglong
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfConvexShape_getPoint(shape, index)


Loader.GRAPHICS.sfConvexShape_setPointCount.restype = None
Loader.GRAPHICS.sfConvexShape_setPointCount.argtypes = [ctypes.POINTER(sfConvexShape), ctypes.c_ulonglong]

def sfConvexShape_setPointCount(shape, count):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		count: ctypes.c_ulonglong
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setPointCount(shape, count)


Loader.GRAPHICS.sfConvexShape_setPoint.restype = None
Loader.GRAPHICS.sfConvexShape_setPoint.argtypes = [ctypes.POINTER(sfConvexShape), ctypes.c_ulonglong, sfVector2f]

def sfConvexShape_setPoint(shape, index, point):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
		index: ctypes.c_ulonglong
		point: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfConvexShape_setPoint(shape, index, point)


Loader.GRAPHICS.sfConvexShape_getLocalBounds.restype = sfFloatRect
Loader.GRAPHICS.sfConvexShape_getLocalBounds.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getLocalBounds(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfConvexShape_getLocalBounds(shape)


Loader.GRAPHICS.sfConvexShape_getGlobalBounds.restype = sfFloatRect
Loader.GRAPHICS.sfConvexShape_getGlobalBounds.argtypes = [ctypes.POINTER(sfConvexShape)]

def sfConvexShape_getGlobalBounds(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfConvexShape)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfConvexShape_getGlobalBounds(shape)


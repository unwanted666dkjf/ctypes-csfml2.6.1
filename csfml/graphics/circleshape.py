import ctypes

from .rect import (
    sfIntRect,
    sfFloatRect
)
from .types import (
    sfCircleShape,
    sfTexture
)
from .color import sfColor
from .transform import sfTransform

from ..loader import Loader
from ..system.vector2 import sfVector2f


Loader.GRAPHICS.sfCircleShape_create.restype = ctypes.POINTER(sfCircleShape)

def sfCircleShape_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfCircleShape)
	'''
	return Loader.GRAPHICS.sfCircleShape_create()


Loader.GRAPHICS.sfCircleShape_copy.restype = ctypes.POINTER(sfCircleShape)
Loader.GRAPHICS.sfCircleShape_copy.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_copy(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		ctypes.POINTER(sfCircleShape)
	'''
	return Loader.GRAPHICS.sfCircleShape_copy(shape)


Loader.GRAPHICS.sfCircleShape_destroy.restype = None
Loader.GRAPHICS.sfCircleShape_destroy.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_destroy(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_destroy(shape)


Loader.GRAPHICS.sfCircleShape_setPosition.restype = None
Loader.GRAPHICS.sfCircleShape_setPosition.argtypes = [ctypes.POINTER(sfCircleShape), sfVector2f]

def sfCircleShape_setPosition(shape, position):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		position: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setPosition(shape, position)


Loader.GRAPHICS.sfCircleShape_setRotation.restype = None
Loader.GRAPHICS.sfCircleShape_setRotation.argtypes = [ctypes.POINTER(sfCircleShape), ctypes.c_float]

def sfCircleShape_setRotation(shape, angle):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setRotation(shape, angle)


Loader.GRAPHICS.sfCircleShape_setScale.restype = None
Loader.GRAPHICS.sfCircleShape_setScale.argtypes = [ctypes.POINTER(sfCircleShape), sfVector2f]

def sfCircleShape_setScale(shape, scale):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		scale: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setScale(shape, scale)


Loader.GRAPHICS.sfCircleShape_setOrigin.restype = None
Loader.GRAPHICS.sfCircleShape_setOrigin.argtypes = [ctypes.POINTER(sfCircleShape), sfVector2f]

def sfCircleShape_setOrigin(shape, origin):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		origin: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setOrigin(shape, origin)


Loader.GRAPHICS.sfCircleShape_getPosition.restype = sfVector2f
Loader.GRAPHICS.sfCircleShape_getPosition.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getPosition(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfCircleShape_getPosition(shape)


Loader.GRAPHICS.sfCircleShape_getRotation.restype = ctypes.c_float
Loader.GRAPHICS.sfCircleShape_getRotation.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getRotation(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfCircleShape_getRotation(shape)


Loader.GRAPHICS.sfCircleShape_getScale.restype = sfVector2f
Loader.GRAPHICS.sfCircleShape_getScale.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getScale(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfCircleShape_getScale(shape)


Loader.GRAPHICS.sfCircleShape_getOrigin.restype = sfVector2f
Loader.GRAPHICS.sfCircleShape_getOrigin.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getOrigin(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfCircleShape_getOrigin(shape)


Loader.GRAPHICS.sfCircleShape_move.restype = None
Loader.GRAPHICS.sfCircleShape_move.argtypes = [ctypes.POINTER(sfCircleShape), sfVector2f]

def sfCircleShape_move(shape, offset):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		offset: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_move(shape, offset)


Loader.GRAPHICS.sfCircleShape_rotate.restype = None
Loader.GRAPHICS.sfCircleShape_rotate.argtypes = [ctypes.POINTER(sfCircleShape), ctypes.c_float]

def sfCircleShape_rotate(shape, angle):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_rotate(shape, angle)


Loader.GRAPHICS.sfCircleShape_scale.restype = None
Loader.GRAPHICS.sfCircleShape_scale.argtypes = [ctypes.POINTER(sfCircleShape), sfVector2f]

def sfCircleShape_scale(shape, factors):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		factors: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_scale(shape, factors)


Loader.GRAPHICS.sfCircleShape_getTransform.restype = sfTransform
Loader.GRAPHICS.sfCircleShape_getTransform.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getTransform(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfCircleShape_getTransform(shape)


Loader.GRAPHICS.sfCircleShape_getInverseTransform.restype = sfTransform
Loader.GRAPHICS.sfCircleShape_getInverseTransform.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getInverseTransform(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfCircleShape_getInverseTransform(shape)


Loader.GRAPHICS.sfCircleShape_setTexture.restype = None
Loader.GRAPHICS.sfCircleShape_setTexture.argtypes = [ctypes.POINTER(sfCircleShape), ctypes.POINTER(sfTexture), ctypes.c_int]

def sfCircleShape_setTexture(shape, texture, resetRect):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		texture: ctypes.POINTER(sfTexture)
		resetRect: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setTexture(shape, texture, resetRect)


Loader.GRAPHICS.sfCircleShape_setTextureRect.restype = None
Loader.GRAPHICS.sfCircleShape_setTextureRect.argtypes = [ctypes.POINTER(sfCircleShape), sfIntRect]

def sfCircleShape_setTextureRect(shape, rect):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		rect: sfIntRect
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setTextureRect(shape, rect)


Loader.GRAPHICS.sfCircleShape_setFillColor.restype = None
Loader.GRAPHICS.sfCircleShape_setFillColor.argtypes = [ctypes.POINTER(sfCircleShape), sfColor]

def sfCircleShape_setFillColor(shape, color):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setFillColor(shape, color)


Loader.GRAPHICS.sfCircleShape_setOutlineColor.restype = None
Loader.GRAPHICS.sfCircleShape_setOutlineColor.argtypes = [ctypes.POINTER(sfCircleShape), sfColor]

def sfCircleShape_setOutlineColor(shape, color):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setOutlineColor(shape, color)


Loader.GRAPHICS.sfCircleShape_setOutlineThickness.restype = None
Loader.GRAPHICS.sfCircleShape_setOutlineThickness.argtypes = [ctypes.POINTER(sfCircleShape), ctypes.c_float]

def sfCircleShape_setOutlineThickness(shape, thickness):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		thickness: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setOutlineThickness(shape, thickness)


Loader.GRAPHICS.sfCircleShape_getTexture.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfCircleShape_getTexture.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getTexture(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfCircleShape_getTexture(shape)


Loader.GRAPHICS.sfCircleShape_getTextureRect.restype = sfIntRect
Loader.GRAPHICS.sfCircleShape_getTextureRect.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getTextureRect(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		sfIntRect
	'''
	return Loader.GRAPHICS.sfCircleShape_getTextureRect(shape)


Loader.GRAPHICS.sfCircleShape_getFillColor.restype = sfColor
Loader.GRAPHICS.sfCircleShape_getFillColor.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getFillColor(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfCircleShape_getFillColor(shape)


Loader.GRAPHICS.sfCircleShape_getOutlineColor.restype = sfColor
Loader.GRAPHICS.sfCircleShape_getOutlineColor.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getOutlineColor(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfCircleShape_getOutlineColor(shape)


Loader.GRAPHICS.sfCircleShape_getOutlineThickness.restype = ctypes.c_float
Loader.GRAPHICS.sfCircleShape_getOutlineThickness.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getOutlineThickness(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfCircleShape_getOutlineThickness(shape)


Loader.GRAPHICS.sfCircleShape_getPointCount.restype = ctypes.c_ulonglong
Loader.GRAPHICS.sfCircleShape_getPointCount.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getPointCount(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		ctypes.c_ulonglong
	'''
	return Loader.GRAPHICS.sfCircleShape_getPointCount(shape)


Loader.GRAPHICS.sfCircleShape_getPoint.restype = sfVector2f
Loader.GRAPHICS.sfCircleShape_getPoint.argtypes = [ctypes.POINTER(sfCircleShape), ctypes.c_ulonglong]

def sfCircleShape_getPoint(shape, index):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		index: ctypes.c_ulonglong
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfCircleShape_getPoint(shape, index)


Loader.GRAPHICS.sfCircleShape_setRadius.restype = None
Loader.GRAPHICS.sfCircleShape_setRadius.argtypes = [ctypes.POINTER(sfCircleShape), ctypes.c_float]

def sfCircleShape_setRadius(shape, radius):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		radius: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setRadius(shape, radius)


Loader.GRAPHICS.sfCircleShape_getRadius.restype = ctypes.c_float
Loader.GRAPHICS.sfCircleShape_getRadius.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getRadius(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfCircleShape_getRadius(shape)


Loader.GRAPHICS.sfCircleShape_setPointCount.restype = None
Loader.GRAPHICS.sfCircleShape_setPointCount.argtypes = [ctypes.POINTER(sfCircleShape), ctypes.c_ulonglong]

def sfCircleShape_setPointCount(shape, count):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
		count: ctypes.c_ulonglong
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfCircleShape_setPointCount(shape, count)


Loader.GRAPHICS.sfCircleShape_getLocalBounds.restype = sfFloatRect
Loader.GRAPHICS.sfCircleShape_getLocalBounds.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getLocalBounds(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfCircleShape_getLocalBounds(shape)


Loader.GRAPHICS.sfCircleShape_getGlobalBounds.restype = sfFloatRect
Loader.GRAPHICS.sfCircleShape_getGlobalBounds.argtypes = [ctypes.POINTER(sfCircleShape)]

def sfCircleShape_getGlobalBounds(shape):	
	'''
	Args:
		shape: ctypes.POINTER(sfCircleShape)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfCircleShape_getGlobalBounds(shape)


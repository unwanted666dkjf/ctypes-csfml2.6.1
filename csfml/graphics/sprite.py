import ctypes

from .types import (
	sfSprite,
	sfTexture
)

from .color import sfColor
from .transform import sfTransform
from .rect import (
	sfIntRect,
	sfFloatRect
)

from ..loader import Loader
from ..system.vector2 import sfVector2f


Loader.GRAPHICS.sfSprite_create.restype = ctypes.POINTER(sfSprite)

def sfSprite_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfSprite)
	'''
	return Loader.GRAPHICS.sfSprite_create()


Loader.GRAPHICS.sfSprite_copy.restype = ctypes.POINTER(sfSprite)
Loader.GRAPHICS.sfSprite_copy.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_copy(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		ctypes.POINTER(sfSprite)
	'''
	return Loader.GRAPHICS.sfSprite_copy(sprite)


Loader.GRAPHICS.sfSprite_destroy.restype = None
Loader.GRAPHICS.sfSprite_destroy.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_destroy(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_destroy(sprite)


Loader.GRAPHICS.sfSprite_setPosition.restype = None
Loader.GRAPHICS.sfSprite_setPosition.argtypes = [ctypes.POINTER(sfSprite), sfVector2f]

def sfSprite_setPosition(sprite, position):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
		position: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_setPosition(sprite, position)


Loader.GRAPHICS.sfSprite_setRotation.restype = None
Loader.GRAPHICS.sfSprite_setRotation.argtypes = [ctypes.POINTER(sfSprite), ctypes.c_float]

def sfSprite_setRotation(sprite, angle):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_setRotation(sprite, angle)


Loader.GRAPHICS.sfSprite_setScale.restype = None
Loader.GRAPHICS.sfSprite_setScale.argtypes = [ctypes.POINTER(sfSprite), sfVector2f]

def sfSprite_setScale(sprite, scale):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
		scale: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_setScale(sprite, scale)


Loader.GRAPHICS.sfSprite_setOrigin.restype = None
Loader.GRAPHICS.sfSprite_setOrigin.argtypes = [ctypes.POINTER(sfSprite), sfVector2f]

def sfSprite_setOrigin(sprite, origin):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
		origin: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_setOrigin(sprite, origin)


Loader.GRAPHICS.sfSprite_getPosition.restype = sfVector2f
Loader.GRAPHICS.sfSprite_getPosition.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getPosition(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfSprite_getPosition(sprite)


Loader.GRAPHICS.sfSprite_getRotation.restype = ctypes.c_float
Loader.GRAPHICS.sfSprite_getRotation.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getRotation(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfSprite_getRotation(sprite)


Loader.GRAPHICS.sfSprite_getScale.restype = sfVector2f
Loader.GRAPHICS.sfSprite_getScale.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getScale(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfSprite_getScale(sprite)


Loader.GRAPHICS.sfSprite_getOrigin.restype = sfVector2f
Loader.GRAPHICS.sfSprite_getOrigin.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getOrigin(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfSprite_getOrigin(sprite)


Loader.GRAPHICS.sfSprite_move.restype = None
Loader.GRAPHICS.sfSprite_move.argtypes = [ctypes.POINTER(sfSprite), sfVector2f]

def sfSprite_move(sprite, offset):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
		offset: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_move(sprite, offset)


Loader.GRAPHICS.sfSprite_rotate.restype = None
Loader.GRAPHICS.sfSprite_rotate.argtypes = [ctypes.POINTER(sfSprite), ctypes.c_float]

def sfSprite_rotate(sprite, angle):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_rotate(sprite, angle)


Loader.GRAPHICS.sfSprite_scale.restype = None
Loader.GRAPHICS.sfSprite_scale.argtypes = [ctypes.POINTER(sfSprite), sfVector2f]

def sfSprite_scale(sprite, factors):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
		factors: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_scale(sprite, factors)


Loader.GRAPHICS.sfSprite_getTransform.restype = sfTransform
Loader.GRAPHICS.sfSprite_getTransform.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getTransform(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfSprite_getTransform(sprite)


Loader.GRAPHICS.sfSprite_getInverseTransform.restype = sfTransform
Loader.GRAPHICS.sfSprite_getInverseTransform.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getInverseTransform(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfSprite_getInverseTransform(sprite)


Loader.GRAPHICS.sfSprite_setTexture.restype = None
Loader.GRAPHICS.sfSprite_setTexture.argtypes = [ctypes.POINTER(sfSprite), ctypes.POINTER(sfTexture), ctypes.c_int]

def sfSprite_setTexture(sprite, texture, resetRect):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
		texture: ctypes.POINTER(sfTexture)
		resetRect: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_setTexture(sprite, texture, resetRect)


Loader.GRAPHICS.sfSprite_setTextureRect.restype = None
Loader.GRAPHICS.sfSprite_setTextureRect.argtypes = [ctypes.POINTER(sfSprite), sfIntRect]

def sfSprite_setTextureRect(sprite, rectangle):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
		rectangle: sfIntRect
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_setTextureRect(sprite, rectangle)


Loader.GRAPHICS.sfSprite_setColor.restype = None
Loader.GRAPHICS.sfSprite_setColor.argtypes = [ctypes.POINTER(sfSprite), sfColor]

def sfSprite_setColor(sprite, color):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfSprite_setColor(sprite, color)


Loader.GRAPHICS.sfSprite_getTexture.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfSprite_getTexture.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getTexture(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfSprite_getTexture(sprite)


Loader.GRAPHICS.sfSprite_getTextureRect.restype = sfIntRect
Loader.GRAPHICS.sfSprite_getTextureRect.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getTextureRect(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		sfIntRect
	'''
	return Loader.GRAPHICS.sfSprite_getTextureRect(sprite)


Loader.GRAPHICS.sfSprite_getColor.restype = sfColor
Loader.GRAPHICS.sfSprite_getColor.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getColor(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		sfColor
	'''
	return Loader.GRAPHICS.sfSprite_getColor(sprite)


Loader.GRAPHICS.sfSprite_getLocalBounds.restype = sfFloatRect
Loader.GRAPHICS.sfSprite_getLocalBounds.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getLocalBounds(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfSprite_getLocalBounds(sprite)


Loader.GRAPHICS.sfSprite_getGlobalBounds.restype = sfFloatRect
Loader.GRAPHICS.sfSprite_getGlobalBounds.argtypes = [ctypes.POINTER(sfSprite)]

def sfSprite_getGlobalBounds(sprite):	
	'''
	Args:
		sprite: ctypes.POINTER(sfSprite)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfSprite_getGlobalBounds(sprite)


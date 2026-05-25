import ctypes

from .types import sfTransformable
from .transform import sfTransform

from ..loader import Loader
from ..system.vector2 import sfVector2f


Loader.GRAPHICS.sfTransformable_create.restype = ctypes.POINTER(sfTransformable)

def sfTransformable_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfTransformable)
	'''
	return Loader.GRAPHICS.sfTransformable_create()


Loader.GRAPHICS.sfTransformable_copy.restype = ctypes.POINTER(sfTransformable)
Loader.GRAPHICS.sfTransformable_copy.argtypes = [ctypes.POINTER(sfTransformable)]

def sfTransformable_copy(transformable):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
	Returns:
		ctypes.POINTER(sfTransformable)
	'''
	return Loader.GRAPHICS.sfTransformable_copy(transformable)


Loader.GRAPHICS.sfTransformable_destroy.restype = None
Loader.GRAPHICS.sfTransformable_destroy.argtypes = [ctypes.POINTER(sfTransformable)]

def sfTransformable_destroy(transformable):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransformable_destroy(transformable)


Loader.GRAPHICS.sfTransformable_setPosition.restype = None
Loader.GRAPHICS.sfTransformable_setPosition.argtypes = [ctypes.POINTER(sfTransformable), sfVector2f]

def sfTransformable_setPosition(transformable, position):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
		position: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransformable_setPosition(transformable, position)


Loader.GRAPHICS.sfTransformable_setRotation.restype = None
Loader.GRAPHICS.sfTransformable_setRotation.argtypes = [ctypes.POINTER(sfTransformable), ctypes.c_float]

def sfTransformable_setRotation(transformable, angle):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransformable_setRotation(transformable, angle)


Loader.GRAPHICS.sfTransformable_setScale.restype = None
Loader.GRAPHICS.sfTransformable_setScale.argtypes = [ctypes.POINTER(sfTransformable), sfVector2f]

def sfTransformable_setScale(transformable, scale):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
		scale: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransformable_setScale(transformable, scale)


Loader.GRAPHICS.sfTransformable_setOrigin.restype = None
Loader.GRAPHICS.sfTransformable_setOrigin.argtypes = [ctypes.POINTER(sfTransformable), sfVector2f]

def sfTransformable_setOrigin(transformable, origin):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
		origin: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransformable_setOrigin(transformable, origin)


Loader.GRAPHICS.sfTransformable_getPosition.restype = sfVector2f
Loader.GRAPHICS.sfTransformable_getPosition.argtypes = [ctypes.POINTER(sfTransformable)]

def sfTransformable_getPosition(transformable):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfTransformable_getPosition(transformable)


Loader.GRAPHICS.sfTransformable_getRotation.restype = ctypes.c_float
Loader.GRAPHICS.sfTransformable_getRotation.argtypes = [ctypes.POINTER(sfTransformable)]

def sfTransformable_getRotation(transformable):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfTransformable_getRotation(transformable)


Loader.GRAPHICS.sfTransformable_getScale.restype = sfVector2f
Loader.GRAPHICS.sfTransformable_getScale.argtypes = [ctypes.POINTER(sfTransformable)]

def sfTransformable_getScale(transformable):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfTransformable_getScale(transformable)


Loader.GRAPHICS.sfTransformable_getOrigin.restype = sfVector2f
Loader.GRAPHICS.sfTransformable_getOrigin.argtypes = [ctypes.POINTER(sfTransformable)]

def sfTransformable_getOrigin(transformable):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfTransformable_getOrigin(transformable)


Loader.GRAPHICS.sfTransformable_move.restype = None
Loader.GRAPHICS.sfTransformable_move.argtypes = [ctypes.POINTER(sfTransformable), sfVector2f]

def sfTransformable_move(transformable, offset):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
		offset: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransformable_move(transformable, offset)


Loader.GRAPHICS.sfTransformable_rotate.restype = None
Loader.GRAPHICS.sfTransformable_rotate.argtypes = [ctypes.POINTER(sfTransformable), ctypes.c_float]

def sfTransformable_rotate(transformable, angle):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransformable_rotate(transformable, angle)


Loader.GRAPHICS.sfTransformable_scale.restype = None
Loader.GRAPHICS.sfTransformable_scale.argtypes = [ctypes.POINTER(sfTransformable), sfVector2f]

def sfTransformable_scale(transformable, factors):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
		factors: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransformable_scale(transformable, factors)


Loader.GRAPHICS.sfTransformable_getTransform.restype = sfTransform
Loader.GRAPHICS.sfTransformable_getTransform.argtypes = [ctypes.POINTER(sfTransformable)]

def sfTransformable_getTransform(transformable):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfTransformable_getTransform(transformable)


Loader.GRAPHICS.sfTransformable_getInverseTransform.restype = sfTransform
Loader.GRAPHICS.sfTransformable_getInverseTransform.argtypes = [ctypes.POINTER(sfTransformable)]

def sfTransformable_getInverseTransform(transformable):	
	'''
	Args:
		transformable: ctypes.POINTER(sfTransformable)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfTransformable_getInverseTransform(transformable)


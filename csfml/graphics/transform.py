import ctypes

from .rect import sfFloatRect

from ..loader import Loader
from ..system.vector2 import sfVector2f


class sfTransform(ctypes.Structure):
	_fields_ = [
		('matrix', (ctypes.c_float * 9)),
	]


Loader.GRAPHICS.sfTransform_fromMatrix.restype = sfTransform
Loader.GRAPHICS.sfTransform_fromMatrix.argtypes = [ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_float]

def sfTransform_fromMatrix(a00, a01, a02, a10, a11, a12, a20, a21, a22):	
	'''
	Args:
		a00: ctypes.c_float
		a01: ctypes.c_float
		a02: ctypes.c_float
		a10: ctypes.c_float
		a11: ctypes.c_float
		a12: ctypes.c_float
		a20: ctypes.c_float
		a21: ctypes.c_float
		a22: ctypes.c_float
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfTransform_fromMatrix(a00, a01, a02, a10, a11, a12, a20, a21, a22)


Loader.GRAPHICS.sfTransform_getMatrix.restype = None
Loader.GRAPHICS.sfTransform_getMatrix.argtypes = [ctypes.POINTER(sfTransform), ctypes.POINTER(ctypes.c_float)]

def sfTransform_getMatrix(transform, matrix):	
	'''
	Args:
		transform: ctypes.POINTER(sfTransform)
		matrix: ctypes.POINTER(ctypes.c_float)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransform_getMatrix(transform, matrix)


Loader.GRAPHICS.sfTransform_getInverse.restype = sfTransform
Loader.GRAPHICS.sfTransform_getInverse.argtypes = [ctypes.POINTER(sfTransform)]

def sfTransform_getInverse(transform):	
	'''
	Args:
		transform: ctypes.POINTER(sfTransform)
	Returns:
		sfTransform
	'''
	return Loader.GRAPHICS.sfTransform_getInverse(transform)


Loader.GRAPHICS.sfTransform_transformPoint.restype = sfVector2f
Loader.GRAPHICS.sfTransform_transformPoint.argtypes = [ctypes.POINTER(sfTransform), sfVector2f]

def sfTransform_transformPoint(transform, point):	
	'''
	Args:
		transform: ctypes.POINTER(sfTransform)
		point: sfVector2f
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfTransform_transformPoint(transform, point)


Loader.GRAPHICS.sfTransform_transformRect.restype = sfFloatRect
Loader.GRAPHICS.sfTransform_transformRect.argtypes = [ctypes.POINTER(sfTransform), sfFloatRect]

def sfTransform_transformRect(transform, rectangle):	
	'''
	Args:
		transform: ctypes.POINTER(sfTransform)
		rectangle: sfFloatRect
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfTransform_transformRect(transform, rectangle)


Loader.GRAPHICS.sfTransform_combine.restype = None
Loader.GRAPHICS.sfTransform_combine.argtypes = [ctypes.POINTER(sfTransform), ctypes.POINTER(sfTransform)]

def sfTransform_combine(transform, other):	
	'''
	Args:
		transform: ctypes.POINTER(sfTransform)
		other: ctypes.POINTER(sfTransform)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransform_combine(transform, other)


Loader.GRAPHICS.sfTransform_translate.restype = None
Loader.GRAPHICS.sfTransform_translate.argtypes = [ctypes.POINTER(sfTransform), ctypes.c_float, ctypes.c_float]

def sfTransform_translate(transform, x, y):	
	'''
	Args:
		transform: ctypes.POINTER(sfTransform)
		x: ctypes.c_float
		y: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransform_translate(transform, x, y)


Loader.GRAPHICS.sfTransform_rotate.restype = None
Loader.GRAPHICS.sfTransform_rotate.argtypes = [ctypes.POINTER(sfTransform), ctypes.c_float]

def sfTransform_rotate(transform, angle):	
	'''
	Args:
		transform: ctypes.POINTER(sfTransform)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransform_rotate(transform, angle)


Loader.GRAPHICS.sfTransform_rotateWithCenter.restype = None
Loader.GRAPHICS.sfTransform_rotateWithCenter.argtypes = [ctypes.POINTER(sfTransform), ctypes.c_float, ctypes.c_float, ctypes.c_float]

def sfTransform_rotateWithCenter(transform, angle, centerX, centerY):	
	'''
	Args:
		transform: ctypes.POINTER(sfTransform)
		angle: ctypes.c_float
		centerX: ctypes.c_float
		centerY: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransform_rotateWithCenter(transform, angle, centerX, centerY)


Loader.GRAPHICS.sfTransform_scale.restype = None
Loader.GRAPHICS.sfTransform_scale.argtypes = [ctypes.POINTER(sfTransform), ctypes.c_float, ctypes.c_float]

def sfTransform_scale(transform, scaleX, scaleY):	
	'''
	Args:
		transform: ctypes.POINTER(sfTransform)
		scaleX: ctypes.c_float
		scaleY: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransform_scale(transform, scaleX, scaleY)


Loader.GRAPHICS.sfTransform_scaleWithCenter.restype = None
Loader.GRAPHICS.sfTransform_scaleWithCenter.argtypes = [ctypes.POINTER(sfTransform), ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_float]

def sfTransform_scaleWithCenter(transform, scaleX, scaleY, centerX, centerY):	
	'''
	Args:
		transform: ctypes.POINTER(sfTransform)
		scaleX: ctypes.c_float
		scaleY: ctypes.c_float
		centerX: ctypes.c_float
		centerY: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfTransform_scaleWithCenter(transform, scaleX, scaleY, centerX, centerY)


Loader.GRAPHICS.sfTransform_equal.restype = ctypes.c_int
Loader.GRAPHICS.sfTransform_equal.argtypes = [ctypes.POINTER(sfTransform), ctypes.POINTER(sfTransform)]

def sfTransform_equal(left, right):	
	'''
	Args:
		left: ctypes.POINTER(sfTransform)
		right: ctypes.POINTER(sfTransform)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfTransform_equal(left, right)


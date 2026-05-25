import ctypes

from .types import sfView
from .rect import sfFloatRect

from ..loader import Loader
from ..system.vector2 import sfVector2f


Loader.GRAPHICS.sfView_create.restype = ctypes.POINTER(sfView)

def sfView_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfView)
	'''
	return Loader.GRAPHICS.sfView_create()


Loader.GRAPHICS.sfView_createFromRect.restype = ctypes.POINTER(sfView)
Loader.GRAPHICS.sfView_createFromRect.argtypes = [sfFloatRect]

def sfView_createFromRect(rectangle):	
	'''
	Args:
		rectangle: sfFloatRect
	Returns:
		ctypes.POINTER(sfView)
	'''
	return Loader.GRAPHICS.sfView_createFromRect(rectangle)


Loader.GRAPHICS.sfView_copy.restype = ctypes.POINTER(sfView)
Loader.GRAPHICS.sfView_copy.argtypes = [ctypes.POINTER(sfView)]

def sfView_copy(view):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
	Returns:
		ctypes.POINTER(sfView)
	'''
	return Loader.GRAPHICS.sfView_copy(view)


Loader.GRAPHICS.sfView_destroy.restype = None
Loader.GRAPHICS.sfView_destroy.argtypes = [ctypes.POINTER(sfView)]

def sfView_destroy(view):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfView_destroy(view)


Loader.GRAPHICS.sfView_setCenter.restype = None
Loader.GRAPHICS.sfView_setCenter.argtypes = [ctypes.POINTER(sfView), sfVector2f]

def sfView_setCenter(view, center):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
		center: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfView_setCenter(view, center)


Loader.GRAPHICS.sfView_setSize.restype = None
Loader.GRAPHICS.sfView_setSize.argtypes = [ctypes.POINTER(sfView), sfVector2f]

def sfView_setSize(view, size):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
		size: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfView_setSize(view, size)


Loader.GRAPHICS.sfView_setRotation.restype = None
Loader.GRAPHICS.sfView_setRotation.argtypes = [ctypes.POINTER(sfView), ctypes.c_float]

def sfView_setRotation(view, angle):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfView_setRotation(view, angle)


Loader.GRAPHICS.sfView_setViewport.restype = None
Loader.GRAPHICS.sfView_setViewport.argtypes = [ctypes.POINTER(sfView), sfFloatRect]

def sfView_setViewport(view, viewport):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
		viewport: sfFloatRect
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfView_setViewport(view, viewport)


Loader.GRAPHICS.sfView_reset.restype = None
Loader.GRAPHICS.sfView_reset.argtypes = [ctypes.POINTER(sfView), sfFloatRect]

def sfView_reset(view, rectangle):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
		rectangle: sfFloatRect
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfView_reset(view, rectangle)


Loader.GRAPHICS.sfView_getCenter.restype = sfVector2f
Loader.GRAPHICS.sfView_getCenter.argtypes = [ctypes.POINTER(sfView)]

def sfView_getCenter(view):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfView_getCenter(view)


Loader.GRAPHICS.sfView_getSize.restype = sfVector2f
Loader.GRAPHICS.sfView_getSize.argtypes = [ctypes.POINTER(sfView)]

def sfView_getSize(view):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfView_getSize(view)


Loader.GRAPHICS.sfView_getRotation.restype = ctypes.c_float
Loader.GRAPHICS.sfView_getRotation.argtypes = [ctypes.POINTER(sfView)]

def sfView_getRotation(view):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
	Returns:
		ctypes.c_float
	'''
	return Loader.GRAPHICS.sfView_getRotation(view)


Loader.GRAPHICS.sfView_getViewport.restype = sfFloatRect
Loader.GRAPHICS.sfView_getViewport.argtypes = [ctypes.POINTER(sfView)]

def sfView_getViewport(view):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfView_getViewport(view)


Loader.GRAPHICS.sfView_move.restype = None
Loader.GRAPHICS.sfView_move.argtypes = [ctypes.POINTER(sfView), sfVector2f]

def sfView_move(view, offset):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
		offset: sfVector2f
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfView_move(view, offset)


Loader.GRAPHICS.sfView_rotate.restype = None
Loader.GRAPHICS.sfView_rotate.argtypes = [ctypes.POINTER(sfView), ctypes.c_float]

def sfView_rotate(view, angle):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
		angle: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfView_rotate(view, angle)


Loader.GRAPHICS.sfView_zoom.restype = None
Loader.GRAPHICS.sfView_zoom.argtypes = [ctypes.POINTER(sfView), ctypes.c_float]

def sfView_zoom(view, factor):	
	'''
	Args:
		view: ctypes.POINTER(sfView)
		factor: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfView_zoom(view, factor)


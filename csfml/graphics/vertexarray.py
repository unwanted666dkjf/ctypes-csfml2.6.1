import ctypes

from .types import sfVertexArray
from .rect import sfFloatRect
from .vertex import sfVertex

from ..loader import Loader


Loader.GRAPHICS.sfVertexArray_create.restype = ctypes.POINTER(sfVertexArray)

def sfVertexArray_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfVertexArray)
	'''
	return Loader.GRAPHICS.sfVertexArray_create()


Loader.GRAPHICS.sfVertexArray_copy.restype = ctypes.POINTER(sfVertexArray)
Loader.GRAPHICS.sfVertexArray_copy.argtypes = [ctypes.POINTER(sfVertexArray)]

def sfVertexArray_copy(vertexArray):	
	'''
	Args:
		vertexArray: ctypes.POINTER(sfVertexArray)
	Returns:
		ctypes.POINTER(sfVertexArray)
	'''
	return Loader.GRAPHICS.sfVertexArray_copy(vertexArray)


Loader.GRAPHICS.sfVertexArray_destroy.restype = None
Loader.GRAPHICS.sfVertexArray_destroy.argtypes = [ctypes.POINTER(sfVertexArray)]

def sfVertexArray_destroy(vertexArray):	
	'''
	Args:
		vertexArray: ctypes.POINTER(sfVertexArray)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfVertexArray_destroy(vertexArray)


Loader.GRAPHICS.sfVertexArray_getVertexCount.restype = ctypes.c_ulonglong
Loader.GRAPHICS.sfVertexArray_getVertexCount.argtypes = [ctypes.POINTER(sfVertexArray)]

def sfVertexArray_getVertexCount(vertexArray):	
	'''
	Args:
		vertexArray: ctypes.POINTER(sfVertexArray)
	Returns:
		ctypes.c_ulonglong
	'''
	return Loader.GRAPHICS.sfVertexArray_getVertexCount(vertexArray)


Loader.GRAPHICS.sfVertexArray_getVertex.restype = ctypes.POINTER(sfVertex)
Loader.GRAPHICS.sfVertexArray_getVertex.argtypes = [ctypes.POINTER(sfVertexArray), ctypes.c_ulonglong]

def sfVertexArray_getVertex(vertexArray, index):	
	'''
	Args:
		vertexArray: ctypes.POINTER(sfVertexArray)
		index: ctypes.c_ulonglong
	Returns:
		ctypes.POINTER(sfVertex)
	'''
	return Loader.GRAPHICS.sfVertexArray_getVertex(vertexArray, index)


Loader.GRAPHICS.sfVertexArray_clear.restype = None
Loader.GRAPHICS.sfVertexArray_clear.argtypes = [ctypes.POINTER(sfVertexArray)]

def sfVertexArray_clear(vertexArray):	
	'''
	Args:
		vertexArray: ctypes.POINTER(sfVertexArray)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfVertexArray_clear(vertexArray)


Loader.GRAPHICS.sfVertexArray_resize.restype = None
Loader.GRAPHICS.sfVertexArray_resize.argtypes = [ctypes.POINTER(sfVertexArray), ctypes.c_ulonglong]

def sfVertexArray_resize(vertexArray, vertexCount):	
	'''
	Args:
		vertexArray: ctypes.POINTER(sfVertexArray)
		vertexCount: ctypes.c_ulonglong
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfVertexArray_resize(vertexArray, vertexCount)


Loader.GRAPHICS.sfVertexArray_append.restype = None
Loader.GRAPHICS.sfVertexArray_append.argtypes = [ctypes.POINTER(sfVertexArray), sfVertex]

def sfVertexArray_append(vertexArray, vertex):	
	'''
	Args:
		vertexArray: ctypes.POINTER(sfVertexArray)
		vertex: sfVertex
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfVertexArray_append(vertexArray, vertex)


Loader.GRAPHICS.sfVertexArray_setPrimitiveType.restype = None
Loader.GRAPHICS.sfVertexArray_setPrimitiveType.argtypes = [ctypes.POINTER(sfVertexArray), ctypes.c_int]

def sfVertexArray_setPrimitiveType(vertexArray, type_):	
	'''
	Args:
		vertexArray: ctypes.POINTER(sfVertexArray)
		type: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfVertexArray_setPrimitiveType(vertexArray, type_)


Loader.GRAPHICS.sfVertexArray_getPrimitiveType.restype = ctypes.c_int
Loader.GRAPHICS.sfVertexArray_getPrimitiveType.argtypes = [ctypes.POINTER(sfVertexArray)]

def sfVertexArray_getPrimitiveType(vertexArray):	
	'''
	Args:
		vertexArray: ctypes.POINTER(sfVertexArray)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfVertexArray_getPrimitiveType(vertexArray)


Loader.GRAPHICS.sfVertexArray_getBounds.restype = sfFloatRect
Loader.GRAPHICS.sfVertexArray_getBounds.argtypes = [ctypes.POINTER(sfVertexArray)]

def sfVertexArray_getBounds(vertexArray):	
	'''
	Args:
		vertexArray: ctypes.POINTER(sfVertexArray)
	Returns:
		sfFloatRect
	'''
	return Loader.GRAPHICS.sfVertexArray_getBounds(vertexArray)


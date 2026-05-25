import ctypes

from .types import sfVertexBuffer
from .vertex import sfVertex

from ..loader import Loader


class sfVertexBufferUsage:
	sfVertexBufferStream  = 0  # Constantly changing data
	sfVertexBufferDynamic = 1  # Occasionally changing data
	sfVertexBufferStatic  = 2  # Rarely changing data


Loader.GRAPHICS.sfVertexBuffer_create.restype = ctypes.POINTER(sfVertexBuffer)
Loader.GRAPHICS.sfVertexBuffer_create.argtypes = [ctypes.c_uint, ctypes.c_int, ctypes.c_int]

def sfVertexBuffer_create(vertexCount, type_, usage):	
	'''
	Args:
		vertexCount: ctypes.c_uint
		type: ctypes.c_int
		usage: ctypes.c_int
	Returns:
		ctypes.POINTER(sfVertexBuffer)
	'''
	return Loader.GRAPHICS.sfVertexBuffer_create(vertexCount, type_, usage)


Loader.GRAPHICS.sfVertexBuffer_copy.restype = ctypes.POINTER(sfVertexBuffer)
Loader.GRAPHICS.sfVertexBuffer_copy.argtypes = [ctypes.POINTER(sfVertexBuffer)]

def sfVertexBuffer_copy(vertexBuffer):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
	Returns:
		ctypes.POINTER(sfVertexBuffer)
	'''
	return Loader.GRAPHICS.sfVertexBuffer_copy(vertexBuffer)


Loader.GRAPHICS.sfVertexBuffer_destroy.restype = None
Loader.GRAPHICS.sfVertexBuffer_destroy.argtypes = [ctypes.POINTER(sfVertexBuffer)]

def sfVertexBuffer_destroy(vertexBuffer):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfVertexBuffer_destroy(vertexBuffer)


Loader.GRAPHICS.sfVertexBuffer_getVertexCount.restype = ctypes.c_uint
Loader.GRAPHICS.sfVertexBuffer_getVertexCount.argtypes = [ctypes.POINTER(sfVertexBuffer)]

def sfVertexBuffer_getVertexCount(vertexBuffer):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
	Returns:
		ctypes.c_uint
	'''
	return Loader.GRAPHICS.sfVertexBuffer_getVertexCount(vertexBuffer)


Loader.GRAPHICS.sfVertexBuffer_update.restype = ctypes.c_int
Loader.GRAPHICS.sfVertexBuffer_update.argtypes = [ctypes.POINTER(sfVertexBuffer), ctypes.POINTER(sfVertex), ctypes.c_uint, ctypes.c_uint]

def sfVertexBuffer_update(vertexBuffer, vertices, vertexCount, offset):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
		vertices: ctypes.POINTER(sfVertex)
		vertexCount: ctypes.c_uint
		offset: ctypes.c_uint
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfVertexBuffer_update(vertexBuffer, vertices, vertexCount, offset)


Loader.GRAPHICS.sfVertexBuffer_updateFromVertexBuffer.restype = ctypes.c_int
Loader.GRAPHICS.sfVertexBuffer_updateFromVertexBuffer.argtypes = [ctypes.POINTER(sfVertexBuffer), ctypes.POINTER(sfVertexBuffer)]

def sfVertexBuffer_updateFromVertexBuffer(vertexBuffer, other):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
		other: ctypes.POINTER(sfVertexBuffer)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfVertexBuffer_updateFromVertexBuffer(vertexBuffer, other)


Loader.GRAPHICS.sfVertexBuffer_swap.restype = None
Loader.GRAPHICS.sfVertexBuffer_swap.argtypes = [ctypes.POINTER(sfVertexBuffer), ctypes.POINTER(sfVertexBuffer)]

def sfVertexBuffer_swap(left, right):	
	'''
	Args:
		left: ctypes.POINTER(sfVertexBuffer)
		right: ctypes.POINTER(sfVertexBuffer)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfVertexBuffer_swap(left, right)


Loader.GRAPHICS.sfVertexBuffer_getNativeHandle.restype = ctypes.c_uint
Loader.GRAPHICS.sfVertexBuffer_getNativeHandle.argtypes = [ctypes.POINTER(sfVertexBuffer)]

def sfVertexBuffer_getNativeHandle(vertexBuffer):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
	Returns:
		ctypes.c_uint
	'''
	return Loader.GRAPHICS.sfVertexBuffer_getNativeHandle(vertexBuffer)


Loader.GRAPHICS.sfVertexBuffer_setPrimitiveType.restype = None
Loader.GRAPHICS.sfVertexBuffer_setPrimitiveType.argtypes = [ctypes.POINTER(sfVertexBuffer), ctypes.c_int]

def sfVertexBuffer_setPrimitiveType(vertexBuffer, type):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
		type: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfVertexBuffer_setPrimitiveType(vertexBuffer, type)


Loader.GRAPHICS.sfVertexBuffer_getPrimitiveType.restype = ctypes.c_int
Loader.GRAPHICS.sfVertexBuffer_getPrimitiveType.argtypes = [ctypes.POINTER(sfVertexBuffer)]

def sfVertexBuffer_getPrimitiveType(vertexBuffer):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfVertexBuffer_getPrimitiveType(vertexBuffer)


Loader.GRAPHICS.sfVertexBuffer_setUsage.restype = None
Loader.GRAPHICS.sfVertexBuffer_setUsage.argtypes = [ctypes.POINTER(sfVertexBuffer), ctypes.c_int]

def sfVertexBuffer_setUsage(vertexBuffer, usage):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
		usage: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfVertexBuffer_setUsage(vertexBuffer, usage)


Loader.GRAPHICS.sfVertexBuffer_getUsage.restype = ctypes.c_int
Loader.GRAPHICS.sfVertexBuffer_getUsage.argtypes = [ctypes.POINTER(sfVertexBuffer)]

def sfVertexBuffer_getUsage(vertexBuffer):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfVertexBuffer_getUsage(vertexBuffer)


Loader.GRAPHICS.sfVertexBuffer_bind.restype = None
Loader.GRAPHICS.sfVertexBuffer_bind.argtypes = [ctypes.POINTER(sfVertexBuffer)]

def sfVertexBuffer_bind(vertexBuffer):	
	'''
	Args:
		vertexBuffer: ctypes.POINTER(sfVertexBuffer)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfVertexBuffer_bind(vertexBuffer)


Loader.GRAPHICS.sfVertexBuffer_isAvailable.restype = ctypes.c_int

def sfVertexBuffer_isAvailable():	
	'''
	Args:
		void: None
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfVertexBuffer_isAvailable()


import ctypes

from .types import sfBuffer

from ..loader import Loader


Loader.SYSTEM.sfBuffer_create.restype = ctypes.POINTER(sfBuffer)

def sfBuffer_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfBuffer)
	'''
	return Loader.SYSTEM.sfBuffer_create()


Loader.SYSTEM.sfBuffer_destroy.restype = None
Loader.SYSTEM.sfBuffer_destroy.argtypes = [ctypes.POINTER(sfBuffer)]

def sfBuffer_destroy(buffer):	
	'''
	Args:
		buffer: ctypes.POINTER(sfBuffer)
	Returns:
		None
	'''
	return Loader.SYSTEM.sfBuffer_destroy(buffer)


Loader.SYSTEM.sfBuffer_getSize.restype = ctypes.c_ulonglong
Loader.SYSTEM.sfBuffer_getSize.argtypes = [ctypes.POINTER(sfBuffer)]

def sfBuffer_getSize(buffer):	
	'''
	Args:
		buffer: ctypes.POINTER(sfBuffer)
	Returns:
		ctypes.c_ulonglong
	'''
	return Loader.SYSTEM.sfBuffer_getSize(buffer)


Loader.SYSTEM.sfBuffer_getData.restype = ctypes.POINTER(ctypes.c_uint8)
Loader.SYSTEM.sfBuffer_getData.argtypes = [ctypes.POINTER(sfBuffer)]

def sfBuffer_getData(buffer):	
	'''
	Args:
		buffer: ctypes.POINTER(sfBuffer)
	Returns:
		ctypes.POINTER(ctypes.c_uint8)
	'''
	return Loader.SYSTEM.sfBuffer_getData(buffer)


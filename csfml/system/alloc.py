import ctypes

from ..loader import Loader


Loader.SYSTEM.sfFree.restype = None
Loader.SYSTEM.sfFree.argtypes = [ctypes.c_void_p]

def sfFree(ptr):	
	'''
	Args:
		ptr: ctypes.c_void_p
	Returns:
		None
	'''
	return Loader.SYSTEM.sfFree(ptr)


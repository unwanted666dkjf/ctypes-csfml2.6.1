import ctypes

from .types import sfMutex

from ..loader import Loader


Loader.SYSTEM.sfMutex_create.restype = ctypes.POINTER(sfMutex)

def sfMutex_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfMutex)
	'''
	return Loader.SYSTEM.sfMutex_create()


Loader.SYSTEM.sfMutex_destroy.restype = None
Loader.SYSTEM.sfMutex_destroy.argtypes = [ctypes.POINTER(sfMutex)]

def sfMutex_destroy(mutex):	
	'''
	Args:
		mutex: ctypes.POINTER(sfMutex)
	Returns:
		None
	'''
	return Loader.SYSTEM.sfMutex_destroy(mutex)


Loader.SYSTEM.sfMutex_lock.restype = None
Loader.SYSTEM.sfMutex_lock.argtypes = [ctypes.POINTER(sfMutex)]

def sfMutex_lock(mutex):	
	'''
	Args:
		mutex: ctypes.POINTER(sfMutex)
	Returns:
		None
	'''
	return Loader.SYSTEM.sfMutex_lock(mutex)


Loader.SYSTEM.sfMutex_unlock.restype = None
Loader.SYSTEM.sfMutex_unlock.argtypes = [ctypes.POINTER(sfMutex)]

def sfMutex_unlock(mutex):	
	'''
	Args:
		mutex: ctypes.POINTER(sfMutex)
	Returns:
		None
	'''
	return Loader.SYSTEM.sfMutex_unlock(mutex)


import ctypes
import sys


if sys.platform == 'win32':
	sfWindowHandle = ctypes.c_void_p
elif sys.platform == 'linux' or sys.platform == 'linux2':
	sfWindowHandle = ctypes.c_ulong
else:
	sfWindowHandle = ctypes.c_void_p
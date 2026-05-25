import ctypes

from .types import sfCursor

from ..loader import Loader
from ..system.vector2 import sfVector2u


class sfCursorType:
	sfCursorArrow                       = 0  # Arrow cursor (default)
	sfCursorArrowWait                   = 1  # Busy arrow cursor
	sfCursorWait                        = 2  # Busy cursor
	sfCursorText                        = 3  # I-beam cursor for text entry
	sfCursorHand                        = 4  # Pointing hand cursor
	sfCursorSizeHorizontal              = 5  # Horizontal double arrow cursor
	sfCursorSizeVertical                = 6  # Vertical double arrow cursor
	sfCursorSizeTopLeftBottomRight      = 7  # Diagonal double arrow cursor
	sfCursorSizeBottomLeftTopRight      = 8  # Diagonal double arrow cursor
	sfCursorSizeLeft                    = 9  # Left arrow cursor
	sfCursorSizeRight                   = 10 # Right arrow cursor
	sfCursorSizeTop                     = 11 # Up arrow cursor
	sfCursorSizeBottom                  = 12 # Down arrow cursor
	sfCursorSizeTopLeft                 = 13 # Top-left arrow cursor
	sfCursorSizeBottomRight             = 14 # Bottom-right arrow cursor
	sfCursorSizeBottomLeft              = 15 # Bottom-left arrow cursor
	sfCursorSizeTopRight                = 16 # Top-right arrow cursor
	sfCursorSizeAll                     = 17 # Combination of both sizes
	sfCursorCross                       = 18 # Crosshair cursor
	sfCursorHelp                        = 19 # Help cursor
	sfCursorNotAllowed                  = 20 # Action not allowed cursor


Loader.WINDOW.sfCursor_createFromPixels.restype = ctypes.POINTER(sfCursor)
Loader.WINDOW.sfCursor_createFromPixels.argtypes = [ctypes.POINTER(ctypes.c_uint8), sfVector2u, sfVector2u]

def sfCursor_createFromPixels(pixels, size, hotspot):	
	'''
	Args:
		pixels: ctypes.POINTER(ctypes.c_uint8)
        size: sfVector2u
		hotspot: sfVector2u
	Returns:
		ctypes.POINTER(sfCursor)
	'''
	return Loader.WINDOW.sfCursor_createFromPixels(pixels, size, hotspot)


Loader.WINDOW.sfCursor_createFromSystem.restype = ctypes.POINTER(sfCursor)
Loader.WINDOW.sfCursor_createFromSystem.argtypes = [ctypes.c_int]

def sfCursor_createFromSystem(type_):	
	'''
	Args:
		type: ctypes.c_int
	Returns:
		ctypes.POINTER(sfCursor)
	'''
	return Loader.WINDOW.sfCursor_createFromSystem(type_)


Loader.WINDOW.sfCursor_destroy.restype = None
Loader.WINDOW.sfCursor_destroy.argtypes = [ctypes.POINTER(sfCursor)]

def sfCursor_destroy(cursor):	
	'''
	Args:
		cursor: ctypes.POINTER(sfCursor)
	Returns:
		None
	'''
	return Loader.WINDOW.sfCursor_destroy(cursor)


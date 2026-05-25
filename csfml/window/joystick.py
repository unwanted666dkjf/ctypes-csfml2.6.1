import ctypes

from ..loader import Loader

from .joystickidentification import sfJoystickIdentification


sfJoystickCount       = 8   # Maximum number of supported joysticks
sfJoystickButtonCount = 32  # Maximum number of supported buttons
sfJoystickAxisCount   = 8   # Maximum number of supported axes


class sfJoystickAxis:
	sfJoystickX    = 0  # The X axis
	sfJoystickY    = 1  # The Y axis
	sfJoystickZ    = 2  # The Z axis
	sfJoystickR    = 3  # The R axis
	sfJoystickU    = 4  # The U axis
	sfJoystickV    = 5  # The V axis
	sfJoystickPovX = 6  # The X axis of the point-of-view hat
	sfJoystickPovY = 7  # The Y axis of the point-of-view hat


Loader.WINDOW.sfJoystick_isConnected.restype = ctypes.c_int
Loader.WINDOW.sfJoystick_isConnected.argtypes = [ctypes.c_uint]

def sfJoystick_isConnected(joystick):	
	'''
	Args:
		joystick: ctypes.c_uint
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfJoystick_isConnected(joystick)


Loader.WINDOW.sfJoystick_getButtonCount.restype = ctypes.c_uint
Loader.WINDOW.sfJoystick_getButtonCount.argtypes = [ctypes.c_uint]

def sfJoystick_getButtonCount(joystick):	
	'''
	Args:
		joystick: ctypes.c_uint
	Returns:
		ctypes.c_uint
	'''
	return Loader.WINDOW.sfJoystick_getButtonCount(joystick)


Loader.WINDOW.sfJoystick_hasAxis.restype = ctypes.c_int
Loader.WINDOW.sfJoystick_hasAxis.argtypes = [ctypes.c_uint, ctypes.c_int]

def sfJoystick_hasAxis(joystick, axis):	
	'''
	Args:
		joystick: ctypes.c_uint
		axis: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfJoystick_hasAxis(joystick, axis)


Loader.WINDOW.sfJoystick_isButtonPressed.restype = ctypes.c_int
Loader.WINDOW.sfJoystick_isButtonPressed.argtypes = [ctypes.c_uint, ctypes.c_uint]

def sfJoystick_isButtonPressed(joystick, button):	
	'''
	Args:
		joystick: ctypes.c_uint
		button: ctypes.c_uint
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfJoystick_isButtonPressed(joystick, button)


Loader.WINDOW.sfJoystick_getAxisPosition.restype = ctypes.c_float
Loader.WINDOW.sfJoystick_getAxisPosition.argtypes = [ctypes.c_uint, ctypes.c_int]

def sfJoystick_getAxisPosition(joystick, axis):	
	'''
	Args:
		joystick: ctypes.c_uint
		axis: ctypes.c_int
	Returns:
		ctypes.c_float
	'''
	return Loader.WINDOW.sfJoystick_getAxisPosition(joystick, axis)


Loader.WINDOW.sfJoystick_getIdentification.restype = sfJoystickIdentification
Loader.WINDOW.sfJoystick_getIdentification.argtypes = [ctypes.c_uint]

def sfJoystick_getIdentification(joystick):	
	'''
	Args:
		joystick: ctypes.c_uint
	Returns:
		sfJoystickIdentification
	'''
	return Loader.WINDOW.sfJoystick_getIdentification(joystick)


Loader.WINDOW.sfJoystick_update.restype = None

def sfJoystick_update():	
	'''
	Args:
		void: None
	Returns:
		None
	'''
	return Loader.WINDOW.sfJoystick_update()


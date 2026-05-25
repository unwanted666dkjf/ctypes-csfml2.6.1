import ctypes


class sfEventType:
	sfEvtClosed                 = 0  # The window requested to be closed
	sfEvtResized                = 1  # The window was resized
	sfEvtLostFocus              = 2  # The window lost the focus
	sfEvtGainedFocus            = 3  # The window gained the focus
	sfEvtTextEntered            = 4  # A character was entered
	sfEvtKeyPressed             = 5  # A key was pressed
	sfEvtKeyReleased            = 6  # A key was released
	sfEvtMouseWheelMoved        = 7  # The mouse wheel was scrolled (deprecated)
	sfEvtMouseWheelScrolled     = 8  # The mouse wheel was scrolled
	sfEvtMouseButtonPressed     = 9  # A mouse button was pressed
	sfEvtMouseButtonReleased    = 10 # A mouse button was released
	sfEvtMouseMoved             = 11 # The mouse cursor moved
	sfEvtMouseEntered           = 12 # The mouse cursor entered the area of the window
	sfEvtMouseLeft              = 13 # The mouse cursor left the area of the window
	sfEvtJoystickButtonPressed  = 14 # A joystick button was pressed
	sfEvtJoystickButtonReleased = 15 # A joystick button was released
	sfEvtJoystickMoved          = 16 # The joystick moved along an axis
	sfEvtJoystickConnected      = 17 # A joystick was connected
	sfEvtJoystickDisconnected   = 18 # A joystick was disconnected
	sfEvtTouchBegan             = 19 # A touch event began
	sfEvtTouchMoved             = 20 # A touch moved
	sfEvtTouchEnded             = 21 # A touch event ended
	sfEvtSensorChanged          = 22 # A sensor value changed

	sfEvtCount                  = 23 # Keep last -- the total number of event type


class sfKeyEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('code', ctypes.c_int),
		('scancode', ctypes.c_int),
		('alt', ctypes.c_int),
		('control', ctypes.c_int),
		('shift', ctypes.c_int),
		('system', ctypes.c_int),
	]


class sfTextEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('unicode', ctypes.c_uint32),
	]


class sfMouseMoveEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('x', ctypes.c_int),
		('y', ctypes.c_int),
	]


class sfMouseButtonEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('button', ctypes.c_int),
		('x', ctypes.c_int),
		('y', ctypes.c_int),
	]


class sfMouseWheelEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('delta', ctypes.c_int),
		('x', ctypes.c_int),
		('y', ctypes.c_int),
	]


class sfMouseWheelScrollEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('wheel', ctypes.c_int),
		('delta', ctypes.c_float),
		('x', ctypes.c_int),
		('y', ctypes.c_int),
	]


class sfJoystickMoveEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('joystickId', ctypes.c_uint),
		('axis', ctypes.c_int),
		('position', ctypes.c_float),
	]


class sfJoystickButtonEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('joystickId', ctypes.c_uint),
		('button', ctypes.c_uint),
	]


class sfJoystickConnectEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('joystickId', ctypes.c_uint),
	]


class sfSizeEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('width', ctypes.c_uint),
		('height', ctypes.c_uint),
	]


class sfTouchEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('finger', ctypes.c_uint),
		('x', ctypes.c_int),
		('y', ctypes.c_int),
	]


class sfSensorEvent(ctypes.Structure):
	_fields_ = [
		('type', ctypes.c_int),
		('sensorType', ctypes.c_int),
		('x', ctypes.c_float),
		('y', ctypes.c_float),
		('z', ctypes.c_float),
	]


class sfEvent(ctypes.Union):
	_fields_ = [
		("type", ctypes.c_int),
		("size", sfSizeEvent),
		("key", sfKeyEvent),
		("text", sfTextEvent),
		("mouseMove", sfMouseMoveEvent),
		("mouseButton", sfMouseButtonEvent),
		("mouseWheel", sfMouseWheelEvent),
		("mouseWheelScroll", sfMouseWheelScrollEvent),
		("joystickMove", sfJoystickMoveEvent),
		("joystickButton", sfJoystickButtonEvent),
		("joystickConnect", sfJoystickConnectEvent),
		("touch", sfTouchEvent),
		("sensor", sfSensorEvent),
	]

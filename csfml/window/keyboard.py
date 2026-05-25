import ctypes

from ..loader import Loader


class sfKeyCode:
	sfKeyUnknown                = -1  # Unhandled key
	sfKeyA                      = 0   # The A key
	sfKeyB                      = 1   # The B key
	sfKeyC                      = 2   # The C key
	sfKeyD                      = 3   # The D key
	sfKeyE                      = 4   # The E key
	sfKeyF                      = 5   # The F key
	sfKeyG                      = 6   # The G key
	sfKeyH                      = 7   # The H key
	sfKeyI                      = 8   # The I key
	sfKeyJ                      = 9   # The J key
	sfKeyK                      = 10  # The K key
	sfKeyL                      = 11  # The L key
	sfKeyM                      = 12  # The M key
	sfKeyN                      = 13  # The N key
	sfKeyO                      = 14  # The O key
	sfKeyP                      = 15  # The P key
	sfKeyQ                      = 16  # The Q key
	sfKeyR                      = 17  # The R key
	sfKeyS                      = 18  # The S key
	sfKeyT                      = 19  # The T key
	sfKeyU                      = 20  # The U key
	sfKeyV                      = 21  # The V key
	sfKeyW                      = 22  # The W key
	sfKeyX                      = 23  # The X key
	sfKeyY                      = 24  # The Y key
	sfKeyZ                      = 25  # The Z key
	sfKeyNum0                   = 26  # The 0 key
	sfKeyNum1                   = 27  # The 1 key
	sfKeyNum2                   = 28  # The 2 key
	sfKeyNum3                   = 29  # The 3 key
	sfKeyNum4                   = 30  # The 4 key
	sfKeyNum5                   = 31  # The 5 key
	sfKeyNum6                   = 32  # The 6 key
	sfKeyNum7                   = 33  # The 7 key
	sfKeyNum8                   = 34  # The 8 key
	sfKeyNum9                   = 35  # The 9 key
	sfKeyEscape                 = 36  # The Escape key
	sfKeyLControl               = 37  # The left Control key
	sfKeyLShift                 = 38  # The left Shift key
	sfKeyLAlt                   = 39  # The left Alt key
	sfKeyLSystem                = 40  # The left OS specific key
	sfKeyRControl               = 41  # The right Control key
	sfKeyRShift                 = 42  # The right Shift key
	sfKeyRAlt                   = 43  # The right Alt key
	sfKeyRSystem                = 44  # The right OS specific key
	sfKeyMenu                   = 45  # The Menu key
	sfKeyLBracket               = 46  # The [ key
	sfKeyRBracket               = 47  # The ] key
	sfKeySemicolon              = 48  # The ; key
	sfKeyComma                  = 49  # The , key
	sfKeyPeriod                 = 50  # The . key
	sfKeyApostrophe             = 51  # The ' key
	sfKeySlash                  = 52  # The / key
	sfKeyBackslash              = 53  # The \ key
	sfKeyGrave                  = 54  # The ` key
	sfKeyEqual                  = 55  # The = key
	sfKeyHyphen                 = 56  # The - key (hyphen)
	sfKeySpace                  = 57  # The Space key
	sfKeyEnter                  = 58  # The Enter/Return key
	sfKeyBackspace              = 59  # The Backspace key
	sfKeyTab                    = 60  # The Tabulation key
	sfKeyPageUp                 = 61  # The Page up key
	sfKeyPageDown               = 62  # The Page down key
	sfKeyEnd                    = 63  # The End key
	sfKeyHome                   = 64
	sfKeyInsert                 = 65  # The Insert key
	sfKeyDelete                 = 66  # The Delete key
	sfKeyAdd                    = 67  # The + key
	sfKeySubtract               = 68  # The - key (minus, usually from numpad)
	sfKeyMultiply               = 69  # The * key
	sfKeyDivide                 = 70  # The / key
	sfKeyLeft                   = 71  # Left arrow
	sfKeyRight                  = 72  # Right arrow
	sfKeyUp                     = 73  # Up arrow
	sfKeyDown                   = 74  # Down arrow
	sfKeyNumpad0                = 75  # The numpad 0 key
	sfKeyNumpad1                = 76  # The numpad 1 key
	sfKeyNumpad2                = 77  # The numpad 2 key
	sfKeyNumpad3                = 78  # The numpad 3 key
	sfKeyNumpad4                = 79  # The numpad 4 key
	sfKeyNumpad5                = 80  # The numpad 5 key
	sfKeyNumpad6                = 81  # The numpad 6 key
	sfKeyNumpad7                = 82  # The numpad 7 key
	sfKeyNumpad8                = 83  # The numpad 8 key
	sfKeyNumpad9                = 84  # The numpad 9 key
	sfKeyF1                     = 85  # The F1 key
	sfKeyF2                     = 86  # The F2 key
	sfKeyF3                     = 87  # The F3 key
	sfKeyF4                     = 88  # The F4 key
	sfKeyF5                     = 89  # The F5 key
	sfKeyF6                     = 90  # The F6 key
	sfKeyF7                     = 91  # The F7 key
	sfKeyF8                     = 92  # The F8 key
	sfKeyF9                     = 93  # The F9 key
	sfKeyF10                    = 94  # The F10 key
	sfKeyF11                    = 95  # The F11 key
	sfKeyF12                    = 96  # The F12 key
	sfKeyF13                    = 97  # The F13 key
	sfKeyF14                    = 98  # The F14 key
	sfKeyF15                    = 99  # The F15 key
	sfKeyPause                  = 100 # The Pause key

	sfKeyCount                  = 101 # Keep last -- total number of keyboard keys

	sfKeyTilde                  = sfKeyGrave     # Deprecated: Use Grave instead
	sfKeyDash                   = sfKeyHyphen    # Deprecated: Use Hyphen instead
	sfKeyBack                   = sfKeyBackspace # Deprecated: Use Backspace instead
	sfKeyBackSlash              = sfKeyBackslash  # Deprecated: Use Backslash instead
	sfKeySemiColon              = sfKeySemicolon  # Deprecated: Use Semicolon instead
	sfKeyReturn                 = sfKeyEnter      # Deprecated: Use Enter instead
	sfKeyQuote                  = sfKeyApostrophe # Deprecated: Use Apostrophe instead


class sfScancode:
	sfScanUnknown               = -1  # Represents any scancode not present in this enum
	sfScanA                     = 0   # Keyboard a and A key
	sfScanB                     = 1   # Keyboard b and B key
	sfScanC                     = 2   # Keyboard c and C key
	sfScanD                     = 3   # Keyboard d and D key
	sfScanE                     = 4   # Keyboard e and E key
	sfScanF                     = 5   # Keyboard f and F key
	sfScanG                     = 6   # Keyboard g and G key
	sfScanH                     = 7   # Keyboard h and H key
	sfScanI                     = 8   # Keyboard i and I key
	sfScanJ                     = 9   # Keyboard j and J key
	sfScanK                     = 10  # Keyboard k and K key
	sfScanL                     = 11  # Keyboard l and L key
	sfScanM                     = 12  # Keyboard m and M key
	sfScanN                     = 13  # Keyboard n and N key
	sfScanO                     = 14  # Keyboard o and O key
	sfScanP                     = 15  # Keyboard p and P key
	sfScanQ                     = 16  # Keyboard q and Q key
	sfScanR                     = 17  # Keyboard r and R key
	sfScanS                     = 18  # Keyboard s and S key
	sfScanT                     = 19  # Keyboard t and T key
	sfScanU                     = 20  # Keyboard u and U key
	sfScanV                     = 21  # Keyboard v and V key
	sfScanW                     = 22  # Keyboard w and W key
	sfScanX                     = 23  # Keyboard x and X key
	sfScanY                     = 24  # Keyboard y and Y key
	sfScanZ                     = 25  # Keyboard z and Z key
	sfScanNum1                  = 26  # Keyboard 1 and ! key
	sfScanNum2                  = 27  # Keyboard 2 and @ key
	sfScanNum3                  = 28  # Keyboard 3 and # key
	sfScanNum4                  = 29  # Keyboard 4 and $ key
	sfScanNum5                  = 30  # Keyboard 5 and % key
	sfScanNum6                  = 31  # Keyboard 6 and ^ key
	sfScanNum7                  = 32  # Keyboard 7 and & key
	sfScanNum8                  = 33  # Keyboard 8 and * key
	sfScanNum9                  = 34  # Keyboard 9 and ) key
	sfScanNum0                  = 35  # Keyboard 0 and ) key
	sfScanEnter                 = 36  # Keyboard Enter/Return key
	sfScanEscape                = 37  # Keyboard Escape key
	sfScanBackspace             = 38  # Keyboard Backspace key
	sfScanTab                   = 39  # Keyboard Tab key
	sfScanSpace                 = 40  # Keyboard Space key
	sfScanHyphen                = 41  # Keyboard - and _ key
	sfScanEqual                 = 42  # Keyboard = and + key
	sfScanLBracket              = 43  # Keyboard [ and { key
	sfScanRBracket              = 44  # Keyboard ] and } key
	sfScanBackslash             = 45  # Keyboard \ and | key
	sfScanSemicolon             = 46  # Keyboard ; and : key
	sfScanApostrophe            = 47  # Keyboard ' and " key
	sfScanGrave                 = 48  # Keyboard ` and ~ key
	sfScanComma                 = 49  # Keyboard , and < key
	sfScanPeriod                = 50  # Keyboard . and > key
	sfScanSlash                 = 51  # Keyboard / and ? key
	sfScanF1                    = 52  # Keyboard F1 key
	sfScanF2                    = 53  # Keyboard F2 key
	sfScanF3                    = 54  # Keyboard F3 key
	sfScanF4                    = 55  # Keyboard F4 key
	sfScanF5                    = 56  # Keyboard F5 key
	sfScanF6                    = 57  # Keyboard F6 key
	sfScanF7                    = 58  # Keyboard F7 key
	sfScanF8                    = 59  # Keyboard F8 key
	sfScanF9                    = 60  # Keyboard F9 key
	sfScanF10                   = 61  # Keyboard F10 key
	sfScanF11                   = 62  # Keyboard F11 key
	sfScanF12                   = 63  # Keyboard F12 key
	sfScanF13                   = 64  # Keyboard F13 key
	sfScanF14                   = 65  # Keyboard F14 key
	sfScanF15                   = 66  # Keyboard F15 key
	sfScanF16                   = 67  # Keyboard F16 key
	sfScanF17                   = 68  # Keyboard F17 key
	sfScanF18                   = 69  # Keyboard F18 key
	sfScanF19                   = 70  # Keyboard F19 key
	sfScanF20                   = 71  # Keyboard F20 key
	sfScanF21                   = 72  # Keyboard F21 key
	sfScanF22                   = 73  # Keyboard F22 key
	sfScanF23                   = 74  # Keyboard F23 key
	sfScanF24                   = 75  # Keyboard F24 key
	sfScanCapsLock              = 76  # Keyboard Caps Lock key
	sfScanPrintScreen           = 77  # Keyboard Print Screen key
	sfScanScrollLock            = 78  # Keyboard Scroll Lock key
	sfScanPause                 = 79  # Keyboard Pause key
	sfScanInsert                = 80  # Keyboard Insert key
	sfScanHome                  = 81  # Keyboard Home key
	sfScanPageUp                = 82  # Keyboard Page Up key
	sfScanDelete                = 83  # Keyboard Delete Forward key
	sfScanEnd                   = 84  # Keyboard End key
	sfScanPageDown              = 85  # Keyboard Page Down key
	sfScanRight                 = 86  # Keyboard Right Arrow key
	sfScanLeft                  = 87  # Keyboard Left Arrow key
	sfScanDown                  = 88  # Keyboard Down Arrow key
	sfScanUp                    = 89  # Keyboard Up Arrow key
	sfScanNumLock               = 90  # Keypad Num Lock and Clear key
	sfScanNumpadDivide          = 91  # Keypad / key
	sfScanNumpadMultiply        = 92  # Keypad * key
	sfScanNumpadMinus           = 93  # Keypad - key
	sfScanNumpadPlus            = 94  # Keypad + key
	sfScanNumpadEqual           = 95  # Keypad = key
	sfScanNumpadEnter           = 96  # Keypad Enter/Return key
	sfScanNumpadDecimal         = 97  # Keypad . and Delete key
	sfScanNumpad1               = 98  # Keypad 1 and End key
	sfScanNumpad2               = 99  # Keypad 2 and Down Arrow key
	sfScanNumpad3               = 100 # Keypad 3 and Page Down key
	sfScanNumpad4               = 101 # Keypad 4 and Left Arrow key
	sfScanNumpad5               = 102 # Keypad 5 key
	sfScanNumpad6               = 103 # Keypad 6 and Right Arrow key
	sfScanNumpad7               = 104 # Keypad 7 and Home key
	sfScanNumpad8               = 105 # Keypad 8 and Up Arrow key
	sfScanNumpad9               = 106 # Keypad 9 and Page Up key
	sfScanNumpad0               = 107 # Keypad 0 and Insert key
	sfScanNonUsBackslash        = 108 # Keyboard Non-US \ and | key
	sfScanApplication           = 109 # Keyboard Application key
	sfScanExecute               = 110 # Keyboard Execute key
	sfScanModeChange            = 111 # Keyboard Mode Change key
	sfScanHelp                  = 112 # Keyboard Help key
	sfScanMenu                  = 113 # Keyboard Menu key
	sfScanSelect                = 114 # Keyboard Select key
	sfScanRedo                  = 115 # Keyboard Redo key
	sfScanUndo                  = 116 # Keyboard Undo key
	sfScanCut                   = 117 # Keyboard Cut key
	sfScanCopy                  = 118 # Keyboard Copy key
	sfScanPaste                 = 119 # Keyboard Paste key
	sfScanVolumeMute            = 120 # Keyboard Volume Mute key
	sfScanVolumeUp              = 121 # Keyboard Volume Up key
	sfScanVolumeDown            = 122 # Keyboard Volume Down key
	sfScanMediaPlayPause        = 123 # Keyboard Media Play Pause key
	sfScanMediaStop             = 124 # Keyboard Media Stop key
	sfScanMediaNextTrack        = 125 # Keyboard Media Next Track key
	sfScanMediaPreviousTrack    = 126 # Keyboard Media Previous Track key
	sfScanLControl              = 127 # Keyboard Left Control key
	sfScanLShift                = 128 # Keyboard Left Shift key
	sfScanLAlt                  = 129 # Keyboard Left Alt key
	sfScanLSystem               = 130 # Keyboard Left System key
	sfScanRControl              = 131 # Keyboard Right Control key
	sfScanRShift                = 132 # Keyboard Right Shift key
	sfScanRAlt                  = 133 # Keyboard Right Alt key
	sfScanRSystem               = 134 # Keyboard Right System key
	sfScanBack                  = 135 # Keyboard Back key
	sfScanForward               = 136 # Keyboard Forward key
	sfScanRefresh               = 137 # Keyboard Refresh key
	sfScanStop                  = 138 # Keyboard Stop key
	sfScanSearch                = 139 # Keyboard Search key
	sfScanFavorites             = 140 # Keyboard Favorites key
	sfScanHomePage              = 141 # Keyboard Home Page key
	sfScanLaunchApplication1    = 142 # Keyboard Launch Application 1 key
	sfScanLaunchApplication2    = 143 # Keyboard Launch Application 2 key
	sfScanLaunchMail            = 144 # Keyboard Launch Mail key
	sfScanLaunchMediaSelect     = 145 # Keyboard Launch Media Select key

	sfScancodeCount             = 146 # Keep last -- the total number of scancodes


Loader.WINDOW.sfKeyboard_isKeyPressed.restype = ctypes.c_int
Loader.WINDOW.sfKeyboard_isKeyPressed.argtypes = [ctypes.c_int]

def sfKeyboard_isKeyPressed(key):	
	'''
	Args:
		key: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfKeyboard_isKeyPressed(key)


Loader.WINDOW.sfKeyboard_isScancodePressed.restype = ctypes.c_int
Loader.WINDOW.sfKeyboard_isScancodePressed.argtypes = [ctypes.c_int]

def sfKeyboard_isScancodePressed(code):	
	'''
	Args:
		code: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfKeyboard_isScancodePressed(code)


Loader.WINDOW.sfKeyboard_localize.restype = ctypes.c_int
Loader.WINDOW.sfKeyboard_localize.argtypes = [ctypes.c_int]

def sfKeyboard_localize(code):	
	'''
	Args:
		code: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfKeyboard_localize(code)


Loader.WINDOW.sfKeyboard_delocalize.restype = ctypes.c_int
Loader.WINDOW.sfKeyboard_delocalize.argtypes = [ctypes.c_int]

def sfKeyboard_delocalize(key):	
	'''
	Args:
		key: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfKeyboard_delocalize(key)


Loader.WINDOW.sfKeyboard_getDescription.restype = ctypes.c_char_p
Loader.WINDOW.sfKeyboard_getDescription.argtypes = [ctypes.c_int]

def sfKeyboard_getDescription(code):	
	'''
	Args:
		code: ctypes.c_int
	Returns:
		ctypes.c_char_p
	'''
	return Loader.WINDOW.sfKeyboard_getDescription(code)


Loader.WINDOW.sfKeyboard_setVirtualKeyboardVisible.restype = None
Loader.WINDOW.sfKeyboard_setVirtualKeyboardVisible.argtypes = [ctypes.c_int]

def sfKeyboard_setVirtualKeyboardVisible(visible):	
	'''
	Args:
		visible: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfKeyboard_setVirtualKeyboardVisible(visible)


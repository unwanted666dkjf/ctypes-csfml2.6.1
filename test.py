import os
import sys
import ctypes
import platform
# import gc
# gc.disable()

# SFML version: 2.6.1

from csfml.loader import Loader

PLATFORM = platform.system().lower()
PATH_VAR = os.getenv('PATH')
if PLATFORM == 'linux':
	LIB_PATH = os.path.join(os.curdir, 'lib', 'linux')
	SFML_PATH = os.path.join(LIB_PATH, 'sfml')
	CSFML_PATH = os.path.join(LIB_PATH, 'csfml')
else:
	LIB_PATH = os.path.join(os.curdir, 'lib', 'win')
	SFML_PATH = ''
	CSFML_PATH = LIB_PATH
LIBS_PATH = SFML_PATH + os.pathsep + CSFML_PATH
TEMP_PATH = PATH_VAR + os.pathsep + LIBS_PATH
os.environ['PATH'] = TEMP_PATH

if PLATFORM == 'linux':
	LD_LIBRARY_PATH = os.getenv('LD_LIBRARY_PATH', '')
	# if doesn't work, set env variables with set_envs.sh
	os.environ['LD_LIBRARY_PATH'] = LIBS_PATH + os.pathsep + LD_LIBRARY_PATH
	Loader.SYSTEM = ctypes.CDLL(os.path.join(CSFML_PATH, 'libcsfml-system.so.2.6.1'))
	Loader.WINDOW = ctypes.CDLL(os.path.join(CSFML_PATH, 'libcsfml-window.so.2.6.1'))
	Loader.GRAPHICS = ctypes.CDLL(os.path.join(CSFML_PATH, 'libcsfml-graphics.so.2.6.1'))
	Loader.AUDIO = ctypes.CDLL(os.path.join(CSFML_PATH, 'libcsfml-audio.so.2.6.1'))
	Loader.NETWORK = ctypes.CDLL(os.path.join(CSFML_PATH, 'libcsfml-network.so.2.6.1'))
else:
	Loader.SYSTEM = ctypes.CDLL(os.path.join(CSFML_PATH, 'csfml-system-2.dll'))
	Loader.WINDOW = ctypes.CDLL(os.path.join(CSFML_PATH, 'csfml-window-2.dll'))
	Loader.GRAPHICS = ctypes.CDLL(os.path.join(CSFML_PATH, 'csfml-graphics-2.dll'))
	Loader.AUDIO = ctypes.CDLL(os.path.join(CSFML_PATH, 'csfml-audio-2.dll'))
	Loader.NETWORK = ctypes.CDLL(os.path.join(CSFML_PATH, 'csfml-network-2.dll'))


if PLATFORM == 'linux':
	os.environ['LD_LIBRARY_PATH'] = LD_LIBRARY_PATH

Loader.LOADED = True

from csfml.window.event import (
	sfEvent,
	sfEventType,
)
from csfml.window.keyboard import (
	sfKeyCode,
	sfKeyboard_isKeyPressed,
)
from csfml.window.mouse import sfMouseButton
from csfml.window.windowbase import sfWindowStyle
from csfml.window.window import sfContextSettings_create
from csfml.window.videomode import sfVideoMode_getDesktopMode

from csfml.graphics.renderwindow import (
	sfRenderWindow_clear,
	sfRenderWindow_close,
	sfRenderWindow_isOpen,
	sfRenderWindow_create,
	sfRenderWindow_destroy,
	sfRenderWindow_setIcon,
	sfRenderWindow_display,
	sfRenderWindow_drawText,
	sfRenderWindow_pollEvent,
	sfRenderWindow_drawSprite,
	sfRenderWindow_setPosition,
	sfRenderWindow_setFramerateLimit,
	sfRenderWindow_drawRectangleShape,
)
from csfml.graphics.image import (
	sfImage_destroy,
	sfImage_getPixelsPtr,
	sfImage_createFromFile,
)
from csfml.graphics.texture import (
	sfTexture_destroy,
	sfTexture_getSize,
	sfTexture_setSmooth,
	sfTexture_createFromFile,
)
from csfml.graphics.rect import (
	sfIntRect,
	sfFloatRect,
	sfFloatRect_contains,
	sfFloatRect_intersects,
)
from csfml.graphics.rectangleshape import (
	sfRectangleShape_move,
	sfRectangleShape_create,
	sfRectangleShape_destroy,
	sfRectangleShape_setSize,
	sfRectangleShape_setPosition,
	sfRectangleShape_setFillColor,
	sfRectangleShape_getLocalBounds,
	sfRectangleShape_getGlobalBounds,
)
from csfml.graphics.sprite import (
	sfSprite_move,
	sfSprite_create,
	sfSprite_destroy,
	sfSprite_setScale,
	sfSprite_setTexture,
	sfSprite_setPosition,
	sfSprite_getLocalBounds,
	sfSprite_getGlobalBounds,
)
from csfml.graphics.color import (
	sfColor,
	sfColor_fromRGB,
	sfColor_fromRGBA
)
from csfml.graphics.font import (
	sfFont_destroy,
	sfFont_createFromFile,
)
from csfml.graphics.text import (
	sfTextStyle,
	sfText_create,
	sfText_destroy,
	sfText_setFont,
	sfText_setStyle,
	sfText_setColor,
	sfText_setString,
	sfText_setPosition,
	sfText_setFillColor,
	sfText_getGlobalBounds,
	sfText_setCharacterSize,
)
from csfml.graphics.renderstates import sfRenderStates_default

from csfml.system.vector2 import (
	sfVector2i,
	sfVector2f
)

from csfml.audio.music import (
	sfMusic_stop,
	sfMusic_play,
	sfMusic_pause,
	sfMusic_destroy,
	sfMusic_setLoop,
	sfMusic_setVolume,
	sfMusic_createFromFile,
)
from csfml.audio.soundbuffer import (
	sfSoundBuffer_destroy,
	sfSoundBuffer_createFromFile,
)
from csfml.audio.sound import (
	sfSound_play,
	sfSound_stop,
	sfSound_create,
	sfSound_destroy,
	sfSound_setBuffer,
	sfSound_setVolume,
)


def to_bytestr(str_):
	if sys.version.startswith('2'):
		return str_
	return bytes(str_.encode('utf-8'))


def main():
	mode = sfVideoMode_getDesktopMode()
	rows, cols, fps = 14, 25, 30
	size = int(mode.height / rows)
	d_w, d_h = mode.width, mode.height
	mode.width, mode.height = int(size * cols * .5), int(size * rows * .7)
	wnd_settings = sfContextSettings_create()
	wnd = sfRenderWindow_create(
		mode,
		to_bytestr('CSFML2 works!'),
		sfWindowStyle.sfDefaultStyle,
		wnd_settings
	)
	sys.stdout.write('Window width: %s | Window height: %s\n' % (mode.width, mode.height))
	icon_file = to_bytestr('./aqua_sad.png')
	icon_img = sfImage_createFromFile(icon_file)
	icon_w, icon_h = 32, 32
	sfRenderWindow_setIcon(
		wnd,
		icon_w, icon_h,
		sfImage_getPixelsPtr(icon_img)
	)
	wnd_pos = sfVector2i()
	wnd_pos.x, wnd_pos.y = int(d_w * .5 - mode.width * .5), int(d_h * .5 - mode.height * .5)
	sfRenderWindow_setPosition(wnd, wnd_pos)
	sfRenderWindow_setFramerateLimit(wnd, fps)
	
	empty_irect = sfIntRect()
	
	aqua_text_path = to_bytestr('aqua.png')
	aqua_text = sfTexture_createFromFile(aqua_text_path, ctypes.byref(empty_irect))
	sfTexture_setSmooth(aqua_text, 1)
	aqua_text_size = sfTexture_getSize(aqua_text)
	aqua_sprite = sfSprite_create()
	aqua_sp_w = size * 12
	aqua_sp_h = 1. * aqua_sp_w * aqua_text_size.y / aqua_text_size.x
	sp_scale = sfVector2f()
	sp_scale.x, sp_scale.y = 1. * aqua_sp_w / aqua_text_size.x, 1. * aqua_sp_h / aqua_text_size.y
	sfSprite_setTexture(aqua_sprite, aqua_text, 0)
	sfSprite_setScale(aqua_sprite, sp_scale)
	sp_pos = sfVector2f()
	sp_pos.x, sp_pos.y = int(mode.width * .5 - aqua_sp_w * .5), int(mode.height * .5 - aqua_sp_h * .5)
	sfSprite_setPosition(aqua_sprite, sp_pos)
	sp_bo = sfSprite_getGlobalBounds(aqua_sprite)
	
	red, blue = sfColor_fromRGB(255, 0, 0), sfColor_fromRGB(0, 0, 255)
	
	rect_size = sfVector2f()
	rect_size.x, rect_size.y = size * 6, size
	rect_y = mode.height - rect_size.y
	r1, r2 = sfRectangleShape_create(), sfRectangleShape_create()
	sfRectangleShape_setSize(r1, rect_size)
	sfRectangleShape_setSize(r2, rect_size)
	r1_pos, r2_pos = sfVector2f(), sfVector2f()
	r1_pos.x, r1_pos.y = 0, rect_y
	sfRectangleShape_setPosition(r1, r1_pos)
	r2_pos.x, r2_pos.y = mode.width - rect_size.x, rect_y
	sfRectangleShape_setPosition(r2, r2_pos)
	speed = int(size * .1)
	r1_bo, r2_bo = sfRectangleShape_getGlobalBounds(r1), sfRectangleShape_getGlobalBounds(r2)
	
	empty_float_r = sfFloatRect()
	
	assert sfFloatRect_intersects(ctypes.byref(r1_bo), ctypes.byref(r2_bo), ctypes.byref(empty_float_r)) == 0
	assert sfFloatRect_intersects(ctypes.byref(sp_bo), ctypes.byref(r2_bo), ctypes.byref(empty_float_r)) == 0
	
	mus_path = to_bytestr('./sunset.ogg')
	mus = sfMusic_createFromFile(mus_path)
	sfMusic_setVolume(mus, 80)
	sfMusic_setLoop(mus, 1)
	sfMusic_play(mus)
	
	snd_path = to_bytestr('./electro.ogg')
	sb = sfSoundBuffer_createFromFile(snd_path)
	snd = sfSound_create()
	sfSound_setBuffer(snd, sb)
	sfSound_setVolume(snd, 80)
	
	fnt_clr = sfColor_fromRGBA(0, 191, 255, 255)
	fnt_path = to_bytestr('./aqua.ttf')
	fnt = sfFont_createFromFile(fnt_path)
	fnt_size = int(size * .7)
	txt = sfText_create()
	sfText_setString(txt, to_bytestr('Aqua is the best goddess!'))
	sfText_setCharacterSize(txt, fnt_size)
	sfText_setFont(txt, fnt)
	sfText_setStyle(txt, sfTextStyle.sfTextBold)
	sfText_setFillColor(txt, fnt_clr)
	txt_bounds = sfText_getGlobalBounds(txt)
	txt_pos = sfVector2f()
	txt_pos.x, txt_pos.y = int(mode.width * .5 - txt_bounds.width * .5), 0
	sfText_setPosition(txt, txt_pos)
	
	bg_clr = sfColor_fromRGBA(120, 219, 226, 255)
	default_rs = sfRenderStates_default()
	running = sfRenderWindow_isOpen(wnd)
	while running:
		
		evt = sfEvent()
		while sfRenderWindow_pollEvent(wnd, ctypes.byref(evt)):
			
			if evt.type == sfEventType.sfEvtClosed:
				running = False
				break
			elif evt.type == sfEventType.sfEvtKeyPressed:
				if evt.key.code == sfKeyCode.sfKeyZ:
					sys.stdout.write('Z\n')
				if evt.key.code == sfKeyCode.sfKeyY:
					sfSound_play(snd)
			elif evt.type == sfEventType.sfEvtMouseButtonPressed:
				if evt.mouseButton.button == sfMouseButton.sfMouseLeft:
					sys.stdout.write('Left\n')
				elif evt.mouseButton.button == sfMouseButton.sfMouseRight:
					sys.stdout.write('Right\n')
				else:
					sys.stdout.write('Mouse button\n')
		
		offs = sfVector2f()
		if sfKeyboard_isKeyPressed(sfKeyCode.sfKeyW):
			offs.x, offs.y = 0, -speed
		if sfKeyboard_isKeyPressed(sfKeyCode.sfKeyS):
			offs.x, offs.y = 0, speed
		if sfKeyboard_isKeyPressed(sfKeyCode.sfKeyD):
			offs.x, offs.y = speed, 0
		if sfKeyboard_isKeyPressed(sfKeyCode.sfKeyA):
			offs.x, offs.y = -speed, 0
		sfRectangleShape_move(r1, offs)
		
		sfRectangleShape_setFillColor(r1, red)
		sfRectangleShape_setFillColor(r2, blue)
		r1_bo, r2_bo = sfRectangleShape_getGlobalBounds(r1), sfRectangleShape_getGlobalBounds(r2)
		if sfFloatRect_intersects(ctypes.byref(r1_bo), ctypes.byref(r2_bo), ctypes.byref(empty_float_r)):
			sfRectangleShape_setFillColor(r1, blue)
			sfRectangleShape_setFillColor(r2, red)
		
		sfRenderWindow_clear(wnd, bg_clr)
		sfRenderWindow_drawSprite(wnd, aqua_sprite, ctypes.byref(default_rs))
		sfRenderWindow_drawRectangleShape(wnd, r1, ctypes.byref(default_rs))
		sfRenderWindow_drawRectangleShape(wnd, r2, ctypes.byref(default_rs))
		sfRenderWindow_drawText(wnd, txt, ctypes.byref(default_rs))
		sfRenderWindow_display(wnd)

	sfRectangleShape_destroy(r1)
	sfRectangleShape_destroy(r2)
	sfImage_destroy(icon_img)
	sfTexture_destroy(aqua_text)
	sfSprite_destroy(aqua_sprite)
	sfMusic_stop(mus)
	sfMusic_destroy(mus)
	sfSound_stop(snd)
	sfSound_destroy(snd)
	sfSoundBuffer_destroy(sb)
	sfText_destroy(txt)
	sfFont_destroy(fnt)
	sfRenderWindow_close(wnd)
	sfRenderWindow_destroy(wnd)


if __name__ == '__main__':
	main()
	os.environ['PATH'] = PATH_VAR
	sys.stdout.write('end\n')
#	gc.enable()

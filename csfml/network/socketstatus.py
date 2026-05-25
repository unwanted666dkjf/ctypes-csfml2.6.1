
class sfSocketStatus:
	sfSocketDone         = 0	# The socket has sent / received the data
	sfSocketNotReady     = 1	# The socket is not ready to send / receive data yet
	sfSocketPartial      = 2	# The socket sent a part of the data
	sfSocketDisconnected = 3	# The TCP socket has been disconnected
	sfSocketError        = 4	# An unexpected error happened

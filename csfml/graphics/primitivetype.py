class sfPrimitiveType:
	sfPoints          = 0  # List of individual points
	sfLines           = 1  # List of individual lines
	sfLineStrip       = 2  # List of connected lines, a point uses the previous point to form a line
	sfTriangles       = 3  # List of individual triangles
	sfTriangleStrip   = 4  # List of connected triangles, a point uses the two previous points to form a triangle
	sfTriangleFan     = 5  # List of connected triangles, a point uses the common center and the previous point to form a triangle
	sfQuads           = 6  # List of individual quads

	sfLinesStrip      = sfLineStrip     # \deprecated Use sfLineStrip instead
	sfTrianglesStrip  = sfTriangleStrip  # \deprecated Use sfTriangleStrip instead
	sfTrianglesFan    = sfTriangleFan    # \deprecated Use sfTriangleFan instead
import math
from PIL import Image

# Pipe (3, 1) center: (3.0, 1.0)
# Pipe (3, 2) center: (3.0, 2.0)
# Distance between centers = 1.0

# Curved pipe sprite:
# Size: 156 x 171 px
# PPU: 155
# Pivot: (0.6891, 0.6754)
# Scale: 0.73 (PIPE_SCALE[1])

# In Unity, rotation is: transform.rotation = Quaternion.Euler(0, 0, -90 * rot)
# Let's check:
# In Level 6 initial:
# (3, 1) was rot 2.
# (3, 2) was rot 1.
# The user rotated them to connect!
# To connect:
# (3, 1) enters from Left and exits to Up:
# What rotation is an elbow that connects Left to Up?
# At rot 0: connects ... let's check!

# Let's determine the opening directions of curved pipe at rot 0, 1, 2, 3:
# At rot 0:
# Bottom opening: (0, -Y) -> Down
# Other opening: (-X, +Y)? Let's check exactly where the opening center is!

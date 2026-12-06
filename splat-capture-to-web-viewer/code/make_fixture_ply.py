#!/usr/bin/env python3
"""Write a small synthetic 3DGS .ply (gaussians on a sphere) with the stdlib. usage: make_fixture_ply.py out.ply [n]"""
import math, random, struct, sys
n = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
props = ["x", "y", "z", "nx", "ny", "nz", "f_dc_0", "f_dc_1", "f_dc_2", "opacity",
         "scale_0", "scale_1", "scale_2", "rot_0", "rot_1", "rot_2", "rot_3"]
hdr = "ply\nformat binary_little_endian 1.0\nelement vertex %d\n" % n + "".join("property float %s\n" % p for p in props) + "end_header\n"
random.seed(7)
with open(sys.argv[1], "wb") as f:
    f.write(hdr.encode())
    for i in range(n):
        u, v = random.random(), random.random()
        th, ph = 2 * math.pi * u, math.acos(2 * v - 1)
        x, y, z = math.sin(ph) * math.cos(th), math.sin(ph) * math.sin(th), math.cos(ph)
        c = ((x + 1) / 2 - 0.5) / 0.28209, ((y + 1) / 2 - 0.5) / 0.28209, ((z + 1) / 2 - 0.5) / 0.28209
        f.write(struct.pack("<17f", x, y, z, 0, 0, 0, c[0], c[1], c[2], 3.0,
                            math.log(0.03), math.log(0.03), math.log(0.03), 1, 0, 0, 0))

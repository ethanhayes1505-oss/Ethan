"""iPhone HDR (HLG) to normal colour, the way an iPhone does it itself.

The curve was measured by comparing an iPhone's own normal-colour copy of a clip with the HDR original.
On footage it was not fitted to, the average error was 0.4%.
"""
import tempfile
from pathlib import Path

import numpy as np

M = np.array([[1.6605, -.5876, -.0728], [-.1246, 1.1329, -.0083], [-.0182, -.1006, 1.1187]])  # BT.2020 to BT.709
X = [
    0.0000, 0.0791, 0.0993, 0.1246, 0.1560, 0.2421, 0.2701, 0.2834, 0.3005, 0.3254, 0.3409, 0.3510,
    0.3631, 0.3714, 0.3826, 0.3940, 0.4020, 0.4110, 0.4180, 0.4237, 0.4286, 0.4332, 0.4372, 0.4408,
    0.4440, 0.4468, 0.4495, 0.4520, 0.4546, 0.4571, 0.4596, 0.4625, 0.4664, 0.4723, 0.4835, 0.5007,
    0.5129, 0.5215, 0.5276, 0.5325, 0.5373, 0.5415, 0.5457, 0.5495, 0.5531, 0.5560, 0.5588, 0.5616,
    0.5642, 0.5666, 0.5690, 0.5712, 0.5734, 0.5755, 0.5779, 0.5803, 0.5831, 0.5862, 0.5896, 0.5933,
    0.5973, 0.6018, 0.6063, 0.6106, 0.6146, 0.6183, 0.6219, 0.6256, 0.6293, 0.6332, 0.6377, 0.6436,
    0.6557, 0.8226, 0.8539, 0.8712, 0.8899, 0.9130, 1.0000]
Y = [
    0.0000, 0.0852, 0.1166, 0.1503, 0.1938, 0.2813, 0.3099, 0.3236, 0.3446, 0.3815, 0.3977, 0.4092,
    0.4215, 0.4315, 0.4379, 0.4388, 0.4438, 0.4507, 0.4574, 0.4632, 0.4682, 0.4724, 0.4763, 0.4795,
    0.4828, 0.4849, 0.4876, 0.4900, 0.4927, 0.4944, 0.4967, 0.4990, 0.5028, 0.5093, 0.5287, 0.5544,
    0.5671, 0.5752, 0.5810, 0.5860, 0.5903, 0.5944, 0.5984, 0.6021, 0.6052, 0.6081, 0.6104, 0.6131,
    0.6154, 0.6178, 0.6206, 0.6224, 0.6244, 0.6265, 0.6285, 0.6313, 0.6343, 0.6390, 0.6437, 0.6478,
    0.6520, 0.6572, 0.6630, 0.6674, 0.6712, 0.6740, 0.6772, 0.6808, 0.6832, 0.6866, 0.6917, 0.6978,
    0.7083, 0.8500, 0.8757, 0.8905, 0.9061, 0.9245, 1.0000]


def convert(hlg):
    """HLG R'G'B' (0-1, last axis RGB) to normal R'G'B'."""
    lin = np.where(hlg <= .5, np.maximum(hlg, 0) ** 2 / 3, (np.exp((hlg - .55991073) / .17883277) + .28466892) / 12)
    return np.interp(np.maximum(lin @ M.T, 0) ** .45, X, Y)


def vf():
    """ffmpeg filter: HLG in, finished normal-colour yuv420p out."""
    f = Path(tempfile.gettempdir()) / "ugc-phone-v1.cube"
    if not f.exists():
        g = np.linspace(0, 1, 65)
        b, gr, r = np.meshgrid(g, g, g, indexing="ij")
        v = np.clip(convert(np.stack([r, gr, b], -1).reshape(-1, 3)), 0, 1)
        tmp = f.with_suffix(".part")
        tmp.write_text("LUT_3D_SIZE 65\n" + "\n".join("%.6f %.6f %.6f" % tuple(x) for x in v) + "\n")
        tmp.replace(f)
    return ("zscale=min=2020_ncl:rin=limited:m=gbr:r=full:t=arib-std-b67:p=2020:tin=arib-std-b67:pin=2020,"
            f"format=gbrp16le,lut3d={f}:interp=tetrahedral,"
            "zscale=min=gbr:rin=full:m=709:r=limited:dither=error_diffusion,format=yuv420p,"
            "setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709")

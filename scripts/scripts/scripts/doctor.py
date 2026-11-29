#!/usr/bin/env python3
"""doctor.py - check what this environment can do. Run first, every session."""
import shutil
import subprocess
import sys

print('stickman-studio doctor')
print('=' * 40)
ok = True

try:
    import PIL
    print(f'Pillow        yes ({PIL.__version__})')
except ImportError:
    print('Pillow        NO  - install with: pip install Pillow')
    ok = False

from PIL import ImageFont
try:
    ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
    print('DejaVu fonts  yes')
except Exception:
    print('DejaVu fonts  no  - built-in bitmap font will be used (labels stay small)')

sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from studio.film import ffmpeg_exe  # noqa: E402

exe = ffmpeg_exe()
if not exe:
    print('ffmpeg        no  - trying pip install imageio-ffmpeg '
          '(works in the Claude app sandbox)')
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q',
                    'imageio-ffmpeg'], capture_output=True)
    exe = ffmpeg_exe()
print(f'ffmpeg        {"yes - " + exe if exe else "NO - GIF via Pillow fallback, no MP4, no voice mux"}')

try:
    import kokoro_onnx  # noqa
    print('kokoro-onnx   yes - free AI voice available')
except ImportError:
    print('kokoro-onnx   not installed - voice.py installs it on first use '
          '(needs PyPI + github.com access)')

print('=' * 40)
if not ok:
    print('NOT READY: install Pillow first. Everything else is optional.')
    sys.exit(1)
print('READY' + ('' if exe else ' (reduced: no MP4/voice; GIF previews + HTML player still work)'))
print('Outputs that always work: storyboard PNG, stills, HTML player.')

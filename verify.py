"""Verify a fresh render using only the original file hashes and Pillow."""
from hashlib import file_digest
from pathlib import Path
from PIL import Image

files = {
    'CharaPaint.png': 'f225e51c785d7fc7f24057e930ab2570e5442f609e2e353da50226c2d12e96d4',
    'CharaClose.png': '4c91e5b0f2fcfe046ae2954a32c54de6a4f2f42708e004f4bec7a334ecba6c0e',
    'CharaPaint.psd': 'b59902cce6ef1d57259195be5c5954f86d5c861fa65b3ab42a2561d37eec7df7',
}
root = Path(__file__).resolve().parent
ok = True
for filename, original in files.items():
    path = root / filename
    if not path.exists():
        raise SystemExit(f'Missing {filename}. Run python CharaPaint.py first.')
    with path.open('rb') as fp:
        match = file_digest(fp, 'sha256').hexdigest() == original
    print(filename, 'identical' if match else 'different file hash')
    ok &= match
with Image.open(root / 'CharaPaint.psd') as image:
    print('PSD layers', image.n_frames)
    ok &= image.n_frames == 31
raise SystemExit(0 if ok else 1)

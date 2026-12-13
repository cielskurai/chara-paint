# Chara Paint

Can a language model draw Chara from *Undertale* using only Python? I asked ChatGPT to try, supplied fan art as visual references, and gave feedback on the eyes, hair, and expression across several revisions. ChatGPT wrote the drawing code. No image generation model was used.

<p align="center">
  <a href="art/CharaPaint.png"><img src="art/CharaPaint.png" width="510" alt="Chara looking up through chestnut bangs, wearing a green sweater with a yellow stripe and a heart locket"></a>
</p>

**[Full portrait](art/CharaPaint.png) · [Face detail](art/CharaClose.png) · [31-layer PSD](art/CharaPaint.psd) · [Python source](CharaPaint.py)**

## Try it from scratch

To see where the pixels come from, put just [CharaPaint.py](CharaPaint.py) and [requirements.txt](requirements.txt) in an empty directory. Use Python 3.12 with a fresh virtual environment.

```sh
python -m pip install -r requirements.txt
python CharaPaint.py
```

The script runs locally with no network requests, API keys, input images, or model weights. It writes files next to the script, overwriting previous renders there. The reference outputs in `art/` stay untouched.

| Command | Output |
| --- | --- |
| `python CharaPaint.py --draft` | Quick preview at 1368 × 1824 |
| `python CharaPaint.py --png` | Portrait at 2160 × 2880 and a 1680 × 1680 face detail |
| `python CharaPaint.py` | Both PNGs and an editable PSD with 31 layers |

## How the drawing works

The script encodes one specific portrait. Each stroke has a path, color, pressure profile, and opacity. Pillow paints the marks onto transparent layers. NumPy handles color washes and paper grain. Fixed random seeds make the dry brush edges and grain repeatable.

To experiment, start with the `smile` layer or the two `ruby` layers for the irises. The `order` list near the end controls how the layers stack. The original comments and PSD layer labels are in Russian.

## Verify the render

Run `python verify.py` after a full render. It checks the files against the original SHA-256 hashes and counts the PSD layers. The reference run used Python 3.12.16, NumPy 2.3.5, and Pillow 13.0.0 on Linux. Other builds may encode the same pixels differently.

## Credits and reuse

Chara is a character from *Undertale* by Toby Fox. This is an unofficial fan project. I haven't verified the artists behind the visual references. If you know the original sources, please open an issue with a link so I can credit them.

The [zlib license](LICENSE) covers the code. It grants no rights to *Undertale*, its characters, or the reference artists' work. If you build on the code, please link back to this repository so people can follow its history. That link is appreciated and optional.

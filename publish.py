"""Optional GitHub publication helper. Run with python publish.py --public or --private."""
import argparse
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

cli = argparse.ArgumentParser(description=__doc__)
choice = cli.add_mutually_exclusive_group(required=True)
choice.add_argument('--public', action='store_true')
choice.add_argument('--private', action='store_true')
options = cli.parse_args()
owner = 'cielskurai'
repo = owner + '/chara-paint'
source = Path(__file__).resolve().parent / 'chara-paint'
def run(*args, cwd=None):
    subprocess.run(args, cwd=cwd, check=True)
for app in ['git', 'gh']:
    if not shutil.which(app):
        raise SystemExit('Install Git and GitHub CLI, then run gh auth login.')
account = subprocess.check_output(['gh','api','user','--jq','.login'],text=True).strip()
if account.lower() != owner:
    raise SystemExit('Sign into GitHub CLI as ' + owner)
with TemporaryDirectory() as temp:
    folder = Path(temp)
    for relative in ['.gitignore','README.md','LICENSE','CharaPaint.py','requirements.txt','verify.py',
                     'art/CharaPaint.png','art/CharaClose.png','art/CharaPaint.psd']:
        target = folder / relative
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(source / relative, target)
    run('git','init','-b','main',cwd=folder)
    run('git','add','.',cwd=folder)
    run('git','-c','user.name='+owner,'-c','user.email=186388445+cielskurai@users.noreply.github.com',
        'commit','-m','Publish Chara Paint, a reproducible Python portrait with 31 layers',cwd=folder)
    run('gh','repo','create',repo,'--public' if options.public else '--private','--source=.',
        '--description','Rendering Chara from Undertale in 31 layers with Python, Pillow and NumPy.',
        '--remote=origin','--push',cwd=folder)
print('https://github.com/'+repo)

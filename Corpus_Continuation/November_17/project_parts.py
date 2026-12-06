"""Keep the MAXQDA working project under GitHub's 100 MB file limit.

The working file, Nuclear_Sustainability_Scientists_300.mqda, must always be complete on disk.
GitHub rejects files over 100 MB, so once the working file reaches 95 MB it is stored in
the repository as two halves plus a checksum, and the full file is no longer tracked:

    Nuclear_Sustainability_Scientists_300.mqda.part1
    Nuclear_Sustainability_Scientists_300.mqda.part2
    Nuclear_Sustainability_Scientists_300.mqda.sha256

Usage (run from this folder or anywhere):
    python project_parts.py join    # before working: rebuild the full .mqda from the parts
    python project_parts.py split   # after working: refresh the parts if the file is >= 95 MB
    python project_parts.py check   # report sizes and whether the parts match the working file

join never overwrites a working file that differs from the parts unless --force is given,
because the local file may hold newer work than the parts.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FULL = HERE / 'Nuclear_Sustainability_Scientists_300.mqda'
PARTS = [FULL.with_name(FULL.name + '.part1'), FULL.with_name(FULL.name + '.part2')]
SUM = FULL.with_name(FULL.name + '.sha256')
LIMIT = 95 * 1024 * 1024
REPO = HERE.parent.parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.run(['git', *args], cwd=REPO, capture_output=True, text=True)


def ignore_full():
    gitignore = REPO / '.gitignore'
    line = str(FULL.relative_to(REPO))
    text = gitignore.read_text(encoding='utf-8') if gitignore.exists() else ''
    if line not in text.splitlines():
        gitignore.write_text(text + ('' if text.endswith('\n') or not text else '\n') + line + '\n', encoding='utf-8')
    git('rm', '--cached', '--quiet', '--ignore-unmatch', line)


def split():
    data = FULL.read_bytes()
    if len(data) < LIMIT and not PARTS[0].exists():
        print(f'{FULL.name} is {len(data)/1048576:.1f} MB; below 95 MB, tracked as a single file')
        return
    half = len(data) // 2
    PARTS[0].write_bytes(data[:half])
    PARTS[1].write_bytes(data[half:])
    SUM.write_text(sha(data) + '  ' + FULL.name + '\n', encoding='utf-8')
    ignore_full()
    git('add', *(str(p.relative_to(REPO)) for p in PARTS + [SUM]), '.gitignore')
    print(f'Split {len(data)/1048576:.1f} MB into two parts of {half/1048576:.1f} and {(len(data)-half)/1048576:.1f} MB')


def joined():
    return PARTS[0].read_bytes() + PARTS[1].read_bytes()


def join(force=False):
    if not all(p.exists() for p in PARTS):
        print('No parts present; the working file is tracked as a single file')
        return
    data = joined()
    expected = SUM.read_text(encoding='utf-8').split()[0]
    if sha(data) != expected:
        sys.exit('Parts do not match the recorded checksum; not joining')
    if FULL.exists() and sha(FULL.read_bytes()) != expected and not force:
        sys.exit(f'{FULL.name} differs from the parts (it may hold newer work). '
                 'Run split to save it, or join --force to replace it with the parts.')
    FULL.write_bytes(data)
    print(f'Rebuilt {FULL.name} ({len(data)/1048576:.1f} MB) from the two parts; checksum verified')


def check():
    size = FULL.stat().st_size if FULL.exists() else 0
    print(f'Working file: {size/1048576:.1f} MB (split threshold 95 MB)')
    if all(p.exists() for p in PARTS):
        same = FULL.exists() and sha(FULL.read_bytes()) == SUM.read_text(encoding='utf-8').split()[0]
        print('Parts present;', 'they match the working file' if same else 'they do NOT match the working file')


if __name__ == '__main__':
    action = sys.argv[1] if len(sys.argv) > 1 else 'check'
    {'split': split, 'join': lambda: join('--force' in sys.argv), 'check': check}[action]()

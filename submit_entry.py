from argparse import ArgumentParser
from pathlib import Path
from shutil import which
from subprocess import run


def main() -> int:
    parser = ArgumentParser(description='Sign and submit an entry with the official make.fun kit.')
    parser.add_argument('--kit-dir', required=True, type=Path, help='Root of the unpacked competition kit')
    parser.add_argument('--keypair', required=True, type=Path, help='Path to the local payout wallet keypair')
    args = parser.parse_args()

    kit = args.kit_dir.expanduser().resolve()
    cli = kit / 'cli' / 'makefun.mjs'
    if not cli.is_file():
        parser.error('--kit-dir must contain cli/makefun.mjs')

    keypair = args.keypair.expanduser().resolve()
    if not keypair.is_file():
        parser.error('--keypair must point to an existing local file')

    node = which('node')
    if node is None:
        parser.error('Node.js was not found on PATH')

    return run(
        [str(Path(node).absolute()), str(cli), 'submit', '--keypair', str(keypair)],
        cwd=kit,
        check=False,
    ).returncode


if __name__ == '__main__':
    raise SystemExit(main())

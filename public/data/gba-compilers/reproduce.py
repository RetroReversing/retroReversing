#!/usr/bin/env python3
"""Rerun the GBA compiler article's small comparisons with compilers you already have.

Usage: python3 reproduce.py WORK_FOLDER --binutils arm-none-eabi- \
    --agbcc AGBCC_BIN_FOLDER [--cygnus PATH/TO/cc1] [--gcc296 XGCC_FOLDER]

--agbcc is the folder holding agbcc, old_agbcc and agbcc_arm (pret/agbcc).
--cygnus is a cc1 built from the GCC 2.9-arm-000512 source.
--gcc296 is the folder holding xgcc and cc1 (PascalPixel/alchemy-gcc).
--compare RESULTS.json reports any output that differs from a saved run.
Nothing is downloaded, and no game code is used.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

CASES = Path(__file__).resolve().parent / 'cases'
THUMB = ['-mthumb-interwork', '-O2']


def profiles(args):
    found = {}
    if args.agbcc:
        agbcc = Path(args.agbcc)
        found['agbcc'] = [agbcc / 'agbcc', *THUMB]
        found['agbcc -fprologue-bugfix'] = [agbcc / 'agbcc', *THUMB, '-fprologue-bugfix']
        found['agbcc without interwork'] = [agbcc / 'agbcc', '-O2']
        found['old_agbcc'] = [agbcc / 'old_agbcc', *THUMB]
        found['agbcc_arm'] = [agbcc / 'agbcc_arm', '-quiet', *THUMB]
    if args.cygnus:
        found['Cygnus 2.9-arm-000512'] = [args.cygnus, '-quiet', *THUMB]
    if args.gcc296:
        driver = [Path(args.gcc296) / 'xgcc', '-B' + str(args.gcc296) + '/', '-S', '-mthumb', *THUMB]
        found['GCC 2.96'] = driver
        found['GCC 2.96 -fcall-used-r4'] = [*driver, '-fcall-used-r4']
    return found


def run(command):
    subprocess.run([str(part) for part in command], check=True, capture_output=True, text=True)


def build(case, name, compiler, work, binutils):
    base = work / (case.stem + '.' + re.sub(r'[^A-Za-z0-9]+', '-', name))
    source, assembly, obj, binary = (Path(str(base) + end) for end in ('.i', '.s', '.o', '.bin'))
    if 'xgcc' in str(compiler[0]):  # the driver preprocesses; the others take preprocessed C
        source = case
    else:
        run([binutils + 'cpp', '-nostdinc', '-undef', '-P', case, '-o', source])
    run([*compiler, source, '-o', assembly])
    # Pad with zeros everywhere, so that only instructions and literals are compared.
    text = re.sub(r'(?m)^(\s*\.align\s+2)\s*$', r'\1, 0', assembly.read_text())
    assembly.write_text(text + '\n\t.text\n\t.align 2, 0\n')
    run([binutils + 'as', '-mcpu=arm7tdmi', assembly, '-o', obj])
    run([binutils + 'objcopy', '-O', 'binary', '-j', '.text', obj, binary])
    data = binary.read_bytes()
    return {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('work')
    parser.add_argument('--binutils', default='arm-none-eabi-')
    parser.add_argument('--agbcc')
    parser.add_argument('--cygnus')
    parser.add_argument('--gcc296')
    parser.add_argument('--compare')
    args = parser.parse_args()
    compilers = profiles(args)
    if not compilers:
        parser.error('give at least one of --agbcc, --cygnus and --gcc296')
    work = Path(args.work)
    work.mkdir(parents=True, exist_ok=True)
    results = {}
    for case in sorted(CASES.glob('*.c')):
        results[case.stem] = {name: build(case, name, compiler, work, args.binutils)
                              for name, compiler in compilers.items()}
    (work / 'results.json').write_text(json.dumps({'results': results}, indent=1) + '\n')
    count = sum(len(row) for row in results.values())
    print(f'{count} outputs written to {work / "results.json"}')
    if args.compare:
        saved = json.loads(Path(args.compare).read_text())['results']
        different = [f'{case}: {name}' for case, row in results.items() for name, value in row.items()
                     if saved[case][name] != value]
        print('\n'.join(['differs:', *different]) if different else 'every output has the saved SHA-256')


if __name__ == '__main__':
    main()

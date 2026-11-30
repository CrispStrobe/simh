#!/usr/bin/env python3
"""Build the headless PDP-11 simulator with Emscripten."""
import os
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
output = Path(sys.argv[1] if len(sys.argv) > 1 else root / '.build' / 'pdp11').resolve()
output.mkdir(parents=True, exist_ok=True)
cmake = (root / 'PDP11' / 'CMakeLists.txt').read_text()
sources = re.search(r'add_simulator\(pdp11\s+SOURCES(.+?)\$\{DISPLAYNG\}', cmake, re.S)
if not sources:
    raise RuntimeError('PDP-11 source list could not be resolved')
omitted = {'pdp11_xq.c', 'pdp11_daz.c', 'pdp11_ng.c', 'pdp11_vt.c', 'pdp11_tv.c'}
simulator = ['PDP11/' + name for name in sources.group(1).split() if name not in omitted]
shared = [
    'scp.c', 'sim_console.c', 'sim_fio.c', 'sim_timer.c', 'sim_sock.c',
    'sim_tmxr.c', 'sim_ether.c', 'sim_tape.c', 'sim_disk.c', 'sim_serial.c',
    'sim_video.c', 'sim_imd.c', 'sim_card.c'
]
subprocess.run([
    os.environ.get('EMCC', 'emcc'), '-g2', '-O1', '-I.', '-IPDP11',
    '-DVM_PDP11', '-DBW_PDP11_WASM_HEADLESS', '-DDONT_USE_INTERNAL_ROM', '-DSIM_COMPILER="emcc"', '-DSIM_BUILD_TOOL="wasm"',
    '-sALLOW_MEMORY_GROWTH=1', '-sGROWABLE_ARRAYBUFFERS=0', '-sEXPORTED_RUNTIME_METHODS=FS,callMain',
    '-sMODULARIZE=1', '-sEXPORT_ES6=1', '-sEXIT_RUNTIME=1', '-sSTACK_SIZE=8388608',
    '-sSTACK_OVERFLOW_CHECK=2',
    *simulator, *shared, '-o', str(output / 'pdp11.mjs')
], cwd=root, check=True)

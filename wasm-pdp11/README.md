# Open SIMH PDP-11 WebAssembly build

Build with `python3 wasm-pdp11/build.py` using Emscripten 6.0.2.
Copy `v7.mjs` next to the generated `pdp11.mjs` and `pdp11.wasm`.
The build uses Open SIMH's permissive core and PDP-11 source. Its compile
recipe excludes optional graphics, packet transport libraries and internal
ROM images. Keep the upstream license and source notices with distributions.

`runV7(disk, program)` boots a compatible 10 MiB UNIX V7 RL02 image in a
PDP-11/45 with 18-bit UNIBUS addressing. `program` is a root-level executable
already present on the image. A fresh MEMFS copy is used for each run. The
runner waits for the boot and shell prompts before sending the fixed guest
commands. It returns console text and the guest shell exit status.

Run the entry point in a dedicated worker with a hard host deadline. The
synchronous simulator cannot receive a cancellation message while its CPU
loop is active. The caller must terminate that worker on cancellation or
timeout. The runner caps console output at 256 KiB. No UNIX disk image is
included. Each image has its own distribution terms.

The browser entry `runV7InWorker(disk, program, {signal, timeoutMs})` creates
a dedicated worker and terminates it on completion, cancellation or deadline.
The qualification receipt records the ACK fixture results for C, Pascal,
Modula-2 and BASIC. BASIC currently exits 132 on these fixtures in both
the native and Wasm V7 guests.

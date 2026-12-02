# Electronics Lab

A repository for small, hands-on electronics and embedded systems experiments. Each exercise pairs a concept with an observable result so the learner can predict behavior, test it, and explain what happened. Substantial projects have their own repositories.

## Learning path

Start with circuit fundamentals and ESP32 programming in MicroPython. Use Python on the desktop for scripts and automation, and Wokwi for simulation where it helps isolate firmware behavior. Later exercises will introduce C++ with ESP-IDF, KiCad for schematics and printed circuit boards, and TypeScript for IoT applications.

## Layout

- `experiments/` holds one self-contained directory per exercise, with source, experiment-specific documentation, and Wokwi files where applicable.
- `docs/` holds reusable technical instructions that apply to multiple experiments. Personal learning notes and progress live in the separate Obsidian vault.
- [AGENTS.md](AGENTS.md) is the authoritative source for the engineering, safety, documentation, and authorization rules followed in this repository.

Directories appear in Git once they contain their first meaningful files.

## Prerequisites

- For desktop or simulated exercises, use Git, a code editor, and the tools named by the experiment. Wokwi runs the simulation, and desktop Python is used for local scripts when needed.
- For physical MicroPython exercises, identify the exact ESP32 board and chip, use a USB data cable, and verify the components and power requirements against their documentation. Use `esptool` for firmware installation and `mpremote` to interact with a board running MicroPython. Have a multimeter available when the experiment requires electrical checks.

## Local files and credentials

These files stay on the local machine and are excluded by `.gitignore`:

- Downloaded firmware images go in a `firmware/downloads/` directory.
- Flash backups go in `flash-backups/`.
- Real Wi-Fi passwords and other MicroPython credentials go in `secrets.py`. An experiment that needs credentials ships a `secrets_example.py` with placeholders only; copy it to `secrets.py` and fill in local values.

## Experiment documentation

Each completed experiment documents its objective, components, theory, wiring, source, setup steps, expected and verified behavior, limitations, and official references. Results state whether they came from simulation or physical hardware. See [AGENTS.md](AGENTS.md) for the full checklist.

## Safety

Experiments stay within low-voltage scope. Verify voltage, current, and pin limits for the exact hardware before connecting anything, and never power motors directly from GPIO pins. The complete rules are in [AGENTS.md](AGENTS.md).

## Status

USB serial communication, the MicroPython REPL, temporary script execution, and automatic startup after deployment have been verified on a physical ESP32.

## Experiment index

- [001 - Hello ESP32](experiments/001-hello-esp32/README.md) — completed on hardware. Covers the REPL, running a script from RAM, and deploying it as a startup application.

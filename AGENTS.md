# Electronics Lab agent instructions

## Learning

- Help the owner understand electronics and embedded systems through small, independently testable experiments that connect theory with practice.
- Explain unfamiliar concepts before implementing them. For hardware changes, explain the connections, the role of each signal, and the expected firmware behavior.
- The owner implements simple educational exercises by default. Describe the goal and expected result, then provide explanations, hints, review, and assistance instead of a finished solution. Codex implements more complex functionality when the owner explicitly requests it.
- Work on the requested lesson. Begin future lessons only when explicitly asked.

## Electronics safety

- Identify the exact board, chip, and component models and revisions before selecting GPIO assignments or firmware. Use manufacturer documentation and datasheets.
- Verify supply and logic voltages, current limits, power requirements, and pin compatibility. Verify Arduino-compatible modules individually for the exact ESP32 hardware.
- Connect a 5 V signal directly to an ESP32 GPIO only when the exact hardware explicitly supports it.
- Never power a motor directly from a GPIO pin. Drive it through a driver, and make sure the driver and power source meet the motor's actual voltage, current, and stall-current requirements. A separate physical supply is required only when the existing source cannot meet those requirements safely.
- Keep mains-voltage experiments outside this lab's scope.
- Label verified specifications and assumptions explicitly. Record simulation and physical results separately. Claim physical validation only from actual hardware tests.

## Hardware operations

- Obtain explicit user authorization before erasing flash, flashing firmware, writing to a physical device, or executing a motor-control program.
- Before executing a command that affects hardware, explain its target, effects, and expected result. Confirm the exact serial port and target chip before flashing.
- Obtain authorization before installing system packages, changing shell profiles, or modifying system settings.
- Obtain authorization before installing project dependencies, including packages inside a local Python virtual environment. Read-only inspection of installed tools and packages does not require authorization.

## Software engineering

- Keep experiments self-contained, simple, readable, and predictably organized. Name files and symbols descriptively and use comments to explain hardware assumptions or decisions the code cannot express.
- Apply KISS, DRY, SOLID, and separation of concerns where they make the current experiment easier to understand or test.
- Add dependencies and abstractions when the current exercise requires them. Extract shared code after actual reuse justifies it. Keep production architecture out of small exercises.

## Documentation

Use English for repository documentation, source code, identifiers, and filenames. Explain concepts to the owner in Ukrainian. Keep personal notes and learning history in the separate Obsidian vault. Keep reproducible experiment documentation in this repository.

For each completed experiment, document the following alongside its source code:

- Objective and required components, including exact models where relevant
- Relevant theory, wiring, and pin mapping
- Source code or links to the source files in that experiment
- Setup and execution instructions
- Expected behavior and actual verified results, with the test environment identified
- Known limitations and official references

## Git and security

- Keep credentials, Wi-Fi passwords, access tokens, machine-specific personal paths, and other secrets out of commits. Use repository-relative paths and placeholders in shared examples.
- Keep real MicroPython credentials in an ignored `secrets.py`. When an experiment first requires credentials, add a committed `secrets_example.py` next to it that contains placeholders only. Do not create it earlier.
- Require explicit user authorization before creating commits, pushing changes, or publishing repositories.
- Preserve unrelated user changes. Inspect the worktree before editing, and review the resulting changes and available validation before reporting completion.

## Responsibilities

| Role | Responsibility |
| --- | --- |
| ChatGPT | Mentoring, the learning roadmap, hardware research, and architecture |
| Codex | Primary implementation, software testing, and repository documentation |
| Claude Code | Independent review, debugging, and verification of engineering assumptions |
| User | Physical assembly, measurements, testing, learning, and final decisions |

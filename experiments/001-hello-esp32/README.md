# 001 - Hello ESP32

## Objective

Verify USB serial communication with a physical ESP32, use the MicroPython REPL (Read-Eval-Print Loop), and run the same program first from RAM and then automatically from the device filesystem. This exercise also practices a counted loop, formatted output, and a delay between iterations.

## Prerequisites

| Item | Tested setup |
| --- | --- |
| Board | ESP32-D0WD-V3 revision v3.1, 4 MiB flash, Silicon Labs CP2102 USB-to-UART bridge |
| Connection | Mac and a USB data cable. USB provided power and serial communication. The exercise used no external components or GPIO wiring |
| Firmware | MicroPython ESP32_GENERIC v1.29.0, already installed |
| Host tools | mpremote 1.29.0 for the serial console and deployment. esptool 5.7.0 was used for firmware preparation |

## Program and startup

The owner wrote [main.py](main.py) independently. It imports `time`, prints a start message, and uses `range(1, 6)` to count from 1 through 5. An f-string inserts the counter in each line. `time.sleep(1)` runs only while `i < 5`, so there are four one-second delays. The completion message follows iteration 5.

**RAM** is volatile working memory for variables and code in execution. **Flash** retains the firmware and device filesystem across resets and power cycles. On a normal hardware reset, MicroPython initializes, runs `boot.py` if present for startup configuration, then runs `main.py` if present as the application entry point. When `main.py` finishes, the interactive REPL becomes available. A soft reset initiated from raw REPL skips `main.py`, so use a hardware reset to verify automatic startup. [MicroPython startup sequence](https://docs.micropython.org/en/latest/reference/reset_boot.html)

## Run and deploy

Run the following shell commands from the repository root in the same terminal.

### 1. Connect and discover the serial port

Connect the board to the Mac using a USB data cable. Approve USB accessory access if macOS asks. List the serial devices and identify the CP2102 entry.

```bash
mpremote connect list
PORT="/dev/cu.usbserial-0001"
```

The assignment shows the port used in this session. Substitute the current path from `mpremote connect list` on another machine or after reconnecting.

### 2. Try the REPL, a command, and a local script

| Mode | Purpose |
| --- | --- |
| `repl` | Opens the interactive console. Enter expressions at `>>>` to see their results |
| `exec` | Sends the supplied Python statement for immediate execution on the board |
| `run` | Sends a local script to run from RAM without copying it to the device filesystem |
| `fs cp` | Copies a file to persistent storage. The `:` prefix denotes a path on the board |

```bash
mpremote connect "$PORT" soft-reset repl
```

`soft-reset` restarts the MicroPython interpreter. At the prompt, try `2 + 2`, assign a variable, and print it in the same session. Use Ctrl+] to exit and free the port before running the next commands.

```bash
mpremote connect "$PORT" exec 'print("Hello, ESP32!")'

mpremote connect "$PORT" run \
  experiments/001-hello-esp32/main.py
```

Expect `exec` to print `Hello, ESP32!` and `run` to produce the full output below. [mpremote command reference](https://docs.micropython.org/en/latest/reference/mpremote.html)

### 3. Inspect the filesystem, then deploy

```bash
mpremote connect "$PORT" fs ls
```

**Copying to `:main.py` can overwrite the existing application.** Check the listing first. If `main.py` already exists, inspect it and save a local copy before replacing it.

```bash
mpremote connect "$PORT" fs cp \
  experiments/001-hello-esp32/main.py :main.py

mpremote connect "$PORT" fs cat main.py

mpremote connect "$PORT" repl
```

`fs cat` displays the stored file so you can compare it with the local source. With the serial console open, use the board's hardware reset control. Expect the program output to appear automatically and the prompt to return after the program exits.

## Expected output and verified results

The temporary run produced the expected output, with one-second delays between iterations.

```text
Starting ESP32 experiment
Iteration 1
Iteration 2
Iteration 3
Iteration 4
Iteration 5
Experiment completed
```

- The REPL initially produced repeated malformed output. `soft-reset repl` restored normal interaction. The owner evaluated `2 + 2` successfully and assigned and printed a variable in the same session.
- The owner ran the script temporarily, then copied `main.py` to the device. The device filesystem contained `boot.py` (139 bytes) and `main.py` (165 bytes). Reading `main.py` back succeeded.
- A hardware reset triggered automatic execution. No recurring spontaneous resets were reported during the subsequent observation.

## Limitations

The cause of the malformed output is unknown. The separate test of RAM variable loss across reset remains unconfirmed. This exercise verifies serial I/O and startup behavior on the listed hardware and firmware.

[MicroPython ESP32_GENERIC firmware](https://micropython.org/download/ESP32_GENERIC/)

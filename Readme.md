# Python Piano

A virtual piano that allows a touch typist to play music using their computer keyboard. This program maps standard keyboard keys to piano notes and chords, prioritizing the home row for the most common notes to create an intuitive and ergonomic musical experience.

## Features

* **Realistic Piano Sound:** Uses actual `.wav` samples for authentic notes.
* **Two-Octave Range:** A two-octave layout is available at all times.
* **Octave Shifting:** Instantly shift the entire keyboard up or down by an octave.
* **Chord Functionality:** Play full major chords by holding the `Shift` key.
* **Responsive Input:** Designed to handle rapid key presses without dropping notes.
* **Command-Line Debug Mode:** An optional debug flag (`--debug`) to help troubleshoot issues.

## Requirements

* Python 3.x
* The `pygame` library

## Setup and Installation

Follow these steps to set up and run the program.

### Step 1: Install Python

If you do not have Python installed, download it from the official website: [python.org](https://www.python.org/)

### Step 2: Install the Pygame Library

Open your terminal or command prompt and install `pygame` using `pip`:
```bash
pip install pygame
```

### Step 3: Create the Directory Structure

You must create a specific folder structure for the program to find the sound files. Create a main project folder, and inside it, create a sub-folder named exactly `piano_notes`.

Your final structure should look like this:

```
PythonPiano/
├── piano_keyboard.py  (The main Python script)
└── piano_notes/
    ├── C4.wav
    ├── Cs4.wav
    ├── D4.wav
    ... and so on for all other notes
```

### Step 4: Acquire and Prepare the Piano Sound Files

The program requires individual `.wav` files for each piano note.

#### Recommended Sound Source

A complete, high-quality, and free set of piano samples is the **Salamander Grand Piano**, which is available on The Internet Archive.

* **Download Page:** [Salamander Grand Piano V3 on Archive.org](https://archive.org/details/SalamanderGrandPianoV3)
* **File to Download:** On the right side of the page, find the "DOWNLOAD OPTIONS" box and click the **WAVE** link to download a `.zip` file named `SalamanderGrandPianoV3_wav.zip`.

> **Attribution:** The Salamander Grand Piano samples were created by Alexander Holm. They are used here under the Creative Commons Attribution 3.0 license.

#### Preparing the Files (Crucial Step)

The downloaded sound pack uses a different naming convention than the program expects. You must copy the required files into your `piano_notes` folder and rename them.

1. Unzip the `SalamanderGrandPianoV3_wav.zip` file.
2. Open the folder and find the `.wav` files for octaves 2 through 6.
3. Copy these files into your `piano_notes` folder.
4. Rename the sharp (`#`) and flat (`b`) notes according to the following rules:
   * Replace any `#` in a filename with `s`.
   * Some notes, like C-sharp, are named by their equivalent (D-flat). You must rename these as well.

Here is a clear conversion table:

| Original Filename | Rename to this in `piano_notes` |
|:------------------|:--------------------------------|
| `C#4.wav`         | `Cs4.wav`                       |
| `D#4.wav`         | `Ds4.wav`                       |
| `F#4.wav`         | `Fs4.wav`                       |
| `G#4.wav`         | `Gs4.wav`                       |
| `A#4.wav`         | `As4.wav`                       |
| `Db4.wav`         | `Cs4.wav`  *(This is C-sharp)* |

**You must do this for all sharp/flat notes in all the octaves you plan to use (2 through 6).** The natural notes (e.g., `C4.wav`, `D4.wav`) do not need to be renamed.

## How to Run the Program

Navigate to your main project folder (`PythonPiano/`) in a terminal or command prompt and use the following commands.

#### Normal Mode

To run the program normally:
```bash
python piano_keyboard.py
```

#### Debug Mode

To run the program with detailed logging printed to the console (useful for troubleshooting):
```bash
python piano_keyboard.py --debug
```

## How to Play

The keyboard is laid out to mimic a piano, with the home row acting as the "white keys."

```
           [Black Keys / Sharps]
      W     E           T     Y     U           O     P
      C#    D#          F#    G#    A#          C#    D#
--------------------------------------------------------------
   A     S     D     F     G     H     J     K     L      ;
   C     D     E     F     G     A     B     C     D      E      [White Keys / Naturals]
--------------------------------------------------------------
```

* **Play Notes:** Press the corresponding letter keys (`a`, `s`, `d`, `w`, `e`, etc.).
* **Play Chords:** Hold the `Shift` key while pressing a note key to play its major chord.
* **Change Octave:**
  * Press `z` to shift the entire keyboard down one octave.
  * Press `x` to shift the entire keyboard up one octave.

## Troubleshooting

* **No Sound Plays:** If the program runs but you hear no sound, first check that your computer's audio is on and the correct output device (e.g., headphones, speakers) is selected in your system's sound settings. This is especially important when using Bluetooth devices.
* **`FATAL ERROR: No sound files loaded`:** This error means the program cannot find the `piano_notes` folder or the `.wav` files inside it. Double-check that your directory structure and filenames are exactly as described in Step 3 and Step 4.



import pygame
import os
import argparse # Import the library for command-line arguments

# --- Global DEBUG variable, will be set by the command-line argument ---
DEBUG = False

# --- Configuration ---
WINDOW_WIDTH = 500
WINDOW_HEIGHT = 200
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# --- Helper function for printing debug info ---
def debug_print(message):
    if DEBUG:
        print(message)

# (The rest of the helper functions, constants, and classes remain the same)
def get_mods_string(mods):
    if mods == 0: return "NONE"
    mod_names = []
    if mods & pygame.KMOD_LSHIFT: mod_names.append("LSHIFT")
    if mods & pygame.KMOD_RSHIFT: mod_names.append("RSHIFT")
    if mods & pygame.KMOD_CAPS: mod_names.append("CAPS")
    return " | ".join(mod_names) if mod_names else "NONE"

KEY_TO_NOTE = {
    pygame.K_z: ('C', 0), pygame.K_x: ('C', 0), pygame.K_a: ('C', 0),
    pygame.K_w: ('Cs', 0), pygame.K_s: ('D', 0), pygame.K_e: ('Ds', 0),
    pygame.K_d: ('E', 0), pygame.K_f: ('F', 0), pygame.K_t: ('Fs', 0),
    pygame.K_g: ('G', 0), pygame.K_y: ('Gs', 0), pygame.K_h: ('A', 0),
    pygame.K_u: ('As', 0), pygame.K_j: ('B', 0), pygame.K_k: ('C', 1),
    pygame.K_o: ('Cs', 1), pygame.K_l: ('D', 1), pygame.K_p: ('Ds', 1),
    pygame.K_SEMICOLON: ('E', 1), pygame.K_QUOTE: ('F', 1)
}
CHROMATIC_SCALE = ['C', 'Cs', 'D', 'Ds', 'E', 'F', 'Fs', 'G', 'Gs', 'A', 'As', 'B']
SOUNDS = {}
SOUND_FOLDER = "piano_notes"
MIN_OCTAVE = 2
MAX_OCTAVE = 6

def initialize_mixer_and_sounds():
    """Initializes Pygame's mixer and loads all the sound files."""
    pygame.mixer.pre_init(44100, -16, 2, 1024)
    pygame.init()
    pygame.mixer.set_num_channels(32)
    pygame.key.set_repeat()

    debug_print("Loading piano sounds...")
    for octave in range(MIN_OCTAVE, MAX_OCTAVE + 1):
        for note in CHROMATIC_SCALE:
            sound_file = os.path.join(SOUND_FOLDER, f"{note}{octave}.wav")
            if os.path.exists(sound_file):
                SOUNDS[f"{note}{octave}"] = pygame.mixer.Sound(sound_file)

    if not SOUNDS:
        print(f"FATAL ERROR: No sound files loaded from '{SOUND_FOLDER}'.")
        print("Please ensure the folder exists and contains the required .wav files.")
        return False
    debug_print("...loading complete. Ready to play!")
    return True

def play_note(note_name, octave):
    full_note_name = f"{note_name}{octave}"
    if full_note_name in SOUNDS:
        SOUNDS[full_note_name].play()

def play_major_chord(root_note, octave):
    try:
        root_index = CHROMATIC_SCALE.index(root_note)
        third_index, fifth_index = (root_index + 4), (root_index + 7)
        third_note, third_octave = CHROMATIC_SCALE[third_index % 12], octave + (third_index // 12)
        fifth_note, fifth_octave = CHROMATIC_SCALE[fifth_index % 12], octave + (fifth_index // 12)
        play_note(root_note, octave)
        play_note(third_note, third_octave)
        play_note(fifth_note, fifth_octave)
    except ValueError:
        pass

def main():
    """The main function to run the piano program."""
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Python Piano")
    font = pygame.font.Font(None, 48)

    running = True
    current_octave = 4
    shift_is_down = False

    debug_print("\n--- Starting Session ---")
    if DEBUG: debug_print("Debug mode is ON.")

    while running:
        # UI Drawing
        screen.fill(BLACK)
        text_surface = font.render(f"Current Octave: {current_octave}", True, WHITE)
        screen.blit(text_surface, text_surface.get_rect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2)))
        pygame.display.flip()

        # Event Handling
        for event in pygame.event.get():
            timestamp = pygame.time.get_ticks()

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
                    shift_is_down = True

                key_name = pygame.key.name(event.key)
                mods_str = get_mods_string(pygame.key.get_mods())
                debug_print(f"[{timestamp:>6}ms] KEYDOWN - Key: {key_name} ({event.key}), Unicode: '{event.unicode}', Mods: {mods_str}")

                decision = "DECISION: Ignored"
                if event.key == pygame.K_z:
                    current_octave = max(MIN_OCTAVE, current_octave - 1)
                    decision = f"DECISION: Octave down to {current_octave}"
                elif event.key == pygame.K_x:
                    current_octave = min(MAX_OCTAVE, current_octave + 1)
                    decision = f"DECISION: Octave up to {current_octave}"
                elif event.key in KEY_TO_NOTE:
                    note_name, octave_offset = KEY_TO_NOTE[event.key]
                    final_octave = current_octave + octave_offset

                    if shift_is_down:
                        play_major_chord(note_name, final_octave)
                        decision = f"DECISION: Play Chord {note_name}{final_octave}-Major"
                    else:
                        play_note(note_name, final_octave)
                        decision = f"DECISION: Play Note {note_name}{final_octave}"

                debug_print(f"[{timestamp:>6}ms] {decision}")

            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
                    shift_is_down = False

                key_name = pygame.key.name(event.key)
                debug_print(f"[{timestamp:>6}ms] KEYUP   - Key: {key_name} ({event.key})")

    pygame.quit()

# This is the standard entry point for a Python script.
if __name__ == '__main__':
    # --- *** COMMAND-LINE ARGUMENT HANDLING *** ---
    # 1. Create the parser object
    parser = argparse.ArgumentParser(
        description="A virtual piano played with a typing keyboard."
    )
    # 2. Add the --debug argument. 'action='store_true'' means it's a simple flag.
    parser.add_argument(
        '-d', '--debug',
        action='store_true',
        help='Enable debug mode to print detailed logs to the console.'
    )
    # 3. Parse the arguments provided when the script was run
    args = parser.parse_args()

    # 4. Set the global DEBUG variable based on whether the flag was present
    DEBUG = args.debug
    # --- ------------------------------------ ---

    # Initialize pygame and load sounds
    if initialize_mixer_and_sounds():
        # Run the main program loop
        main()

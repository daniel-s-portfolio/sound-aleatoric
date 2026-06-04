 
import random
import argparse
import numpy as np
import scipy.signal as signal
import scipy.io.wavfile as wavfile
import sounddevice as sd

def generate_aleatoric(filename=None):
    # setup song structures and chord loops
    structures = ["AABB/CC", "ABAB/CD", "AB/CDDD"]
    song_struct = random.choice(structures)
    
    all_loops = [
        ["I", "IV", "ii", "V"], ["I", "vi", "ii", "V"], ["I", "iii", "IV", "iv"],
        ["I", "V", "ii", "V"],  ["I", "vi", "IV", "V"], ["IV", "I", "vi", "IV"],
        ["I", "V", "vi", "I"],  ["I", "IV", "iv", "I"], ["IV", "V", "I", "I"],
        ["vi", "IV", "I", "V"]
    ]

    # get unique section labels for the song structure (no repeats and ignore /)
    sections = []
    for char in song_struct:
        if char != '/' and char not in sections:
            sections.append(char)

    # randomly select a chord loop for each unique section, map them in dictionary
    chosen_loops = random.sample(all_loops, len(sections))
    section_to_loop = dict(zip(sections, chosen_loops))

    # setup key and tempo
    key_midi = random.randint(57, 69) # random key between A3=57 and A4=69
    bpm = random.randint(80, 160)
    
    note_duration_sec = (60.0 / bpm) * 0.5
    sample_rate = 48000

    # setup mappings for chords
    major_scale = [0, 2, 4, 5, 7, 9, 11]
    chord_notes = {
        "I":   [0, 4, 7],
        "ii":  [2, 5, 9],
        "iii": [4, 7, 11],
        "IV":  [5, 9, 0],
        "iv":  [5, 8, 0], 
        "V":   [7, 11, 2],
        "vi":  [9, 0, 4]
    }

    # melody frequencies 
    section_frequencies = {}
    for sec in sections:
        loop = section_to_loop[sec]
        freqs = []
        for chord in loop:
            for _ in range(8):
                # 0.8 probability to pick note from current chord
                if random.random() < 0.8:
                    offset = random.choice(chord_notes[chord])
                else:
                    offset = random.choice(major_scale)
                
                # convert MIDI + offset to freq in Hz
                freq = 440.0 * (2.0 ** ((key_midi + offset - 69) / 12.0))
                freqs.append(freq)
        section_frequencies[sec] = freqs

    # assemble the sequence
    full_melody_freqs = []
    for char in song_struct:
        if char != '/':
            full_melody_freqs.extend(section_frequencies[char])


    samples_per_note = int(sample_rate * note_duration_sec)
    
    # generate a time array for a single note
    t = np.linspace(0, note_duration_sec, samples_per_note, endpoint=False)
    
    # generate waves for each note
    audio_chunks = []
    for freq in full_melody_freqs:
        wave = signal.sawtooth(2 * np.pi * freq * t)
        audio_chunks.append(wave)

    # convert note list into continuous audio 
    full_audio = np.concatenate(audio_chunks)
    volume = 0.2
    audio_16bit = np.int16(full_audio * volume * 32767)

    # output 
    print(f"Generated Structure: {song_struct}")
    print(f"Key (MIDI Root): {key_midi}")
    print(f"Tempo: {bpm} BPM")

    if filename:
        # write to wav file if filename provided
        wavfile.write(filename, sample_rate, audio_16bit)
        print(f"Audio successfully saved to {filename}")
    else:
        # direct playback if no filename
        print("Playing song...")
        sd.play(audio_16bit, samplerate=sample_rate)
        sd.wait()  # blocks until song finishes


def main():
    parser = argparse.ArgumentParser(description="Aleatoric Music Generator (SciPy/NumPy)")
    parser.add_argument("--output", type=str, help="Output filename (ex: --output song.wav)")
    args = parser.parse_args()
    
    generate_aleatoric(args.output)


if __name__ == "__main__":
    main()
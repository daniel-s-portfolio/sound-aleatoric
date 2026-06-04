### Daniel Schuster, CS-516 Computers Sound and Music
- Program to generate a randomized aleatoric song from preset song structure options and chords.
- Can be used to play the generated sound directly on computer speakers, or can be used with the --output flag to save the generated sound as a WAV file.
- I would recommend turning your volume down low before running the program to be careful, then stepping it up as desired.

## Usage
```
# optional: set up python virtual environment
python -m venv .venv
source .venv/bin/activate

# install requirements
pip install -r requirements.txt

# run program with direct audio playback
python code/main.py

# run program and save audio to a .wav file instead of playing directly
python code/main.py --output <filename>.wav
```
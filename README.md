# Savage Bot – Rock Paper Scissors 🎮

A Rock Paper Scissors game with a little extra attitude.

Savage Bot is a Python command-line game where you play against the computer in Classic or Best of Three mode. But instead of ordinary text responses, the bot talks back using prerecorded AI-generated voice lines.

It's not just about winning. It's about surviving the commentary. 

## Game Modes

**Classic**
- Play a single round against the computer.
- The bot reacts to wins, losses, and draws with different voice lines.

**Best of Three**
- Play up to three rounds.
- Scores are tracked throughout the game.
- The final result determines whether you win, lose, or draw the match.

## The Voice Behind the Bot

Initially, I considered using Python's `pyttsx3` library for text-to-speech. However, I wanted the bot to sound more expressive rather than simply reading out text.

I decided to experiment with the **ElevenLabs API** to generate voice lines with more emotion and personality.

This was also my first practical exposure to working with an external API. I learned how to connect to an API, send text as input, receive generated audio, and save the returned audio data as MP3 files.

### Why Prerecorded Voice Lines?

I initially tried integrating the ElevenLabs API directly into the game so that voice lines could be generated during gameplay.

However, the response time was noticeably slow and depended on an active internet connection. This interrupted the flow of the game.

Instead, I generated the voice lines individually, saved them as MP3 files inside the `savage_bot/` folder, and used `playsound3` to play them whenever needed.

This made gameplay faster and allowed the game to work without an internet connection after the audio files and required packages were downloaded.

### Custom Voice Lines

You can also generate your own voice lines using the included `elevenlabs_voice.py` file.

To do this:

1. Install the required packages:

```bash
pip install elevenlabs python-dotenv playsound3
```

2. Get an API key from [ElevenLabs](https://elevenlabs.io/).

3. Create a `.env` file in the project directory and add:

```env
ELEVENLABS_API_KEY=your_api_key_here
```

4. Open `elevenlabs_voice.py` and edit the text inside the `text` parameter:

```python
text="Your custom voice line goes here!"
```

5. Change the output filename in the file if you want to save it as a different audio clip:

```python
with open("savage_bot/your_voice.mp3", "wb") as f:
```

6. Run the file:

```bash
python elevenlabs_voice.py
```

The generated audio will be saved in the specified location. You can then reference that MP3 file in the main game code.

**Note:** Generating voice lines requires an ElevenLabs API key and internet access. API usage may be subject to account limits and pricing.

## Getting Started

**Requirements:** Python 3

1. Clone this repository.
2. Install the required package:

```bash
pip install playsound3
```

3. Run the game:

```bash
python main.py
```

No API key or internet connection is required to play the game because the voice lines are already included.

## Controls

| Input | Action |
| --- | --- |
| `1` | Play the game |
| `2` | View the rules |
| `r` | Rock |
| `p` | Paper |
| `s` | Scissor |
| Press Enter | Play again |
| `exit` | Exit the current game |

## What I Learned

- Working with Python functions, loops, conditions, and dictionaries.
- Using random selection to create varied game responses.
- Playing audio files programmatically.
- Connecting to an external API using ElevenLabs.
- Generating and saving API responses as audio files.
- Managing API keys using environment variables.
- Making a design decision based on performance and user experience.

## Project Status

A personal Python project built to experiment with game logic, audio playback, and API integration. The game currently uses prerecorded voice lines, with the option to generate additional ones using ElevenLabs.
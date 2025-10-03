import numpy as np
import wave
from pathlib import Path


def generate_medieval_sound(frequency, duration, volume=0.5, sample_rate=44100):
    """Generate a simple medieval-style tone"""
    t = np.linspace(0, duration, int(sample_rate * duration))

    # Create a medieval-sounding waveform (sine with harmonics)
    wave_data = volume * (
        np.sin(2 * np.pi * frequency * t)
        + 0.3 * np.sin(2 * np.pi * 2 * frequency * t)
        + 0.1 * np.sin(2 * np.pi * 3 * frequency * t)
    )

    # Convert to 16-bit integers
    wave_data = (wave_data * 32767).astype(np.int16)

    return wave_data


def save_sound(filename, wave_data, sample_rate=44100):
    """Save generated sound to WAV file"""
    with wave.open(filename, "w") as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(wave_data.tobytes())


def generate_all_sounds():
    """Generate all medieval sound effects"""
    sounds_dir = Path("assets/sounds")
    sounds_dir.mkdir(parents=True, exist_ok=True)

    # Define medieval sound parameters
    sound_params = {
        'ui/click.wav': (659, 0.1, 0.3),  # E5 - sword click
        'ui/hover.wav': (784, 0.08, 0.2),  # G5 - arrow hover
        'ui/page_turn.wav': (523, 0.15, 0.4),  # C5 - parchment
        'ui/notification.wav': (1047, 0.2, 0.5),  # C6 - bell
        'effects/sword_clash.wav': (330, 0.3, 0.7),  # E4 - clash
        'effects/magic_spell.wav': (880, 0.4, 0.6),  # A5 - magic
        # Fanfare as a short sequence will be concatenated
        'effects/fanfare.wav': ((659, 0.1, 0.5), (784, 0.1, 0.5), (1047, 0.2, 0.6)),
        'effects/trumpet.wav': (880, 0.3, 0.8),  # A5 - trumpet
        'effects/achievement.wav': (1047, 0.5, 0.9),  # C6 - achievement
        'effects/error_buzz.wav': (220, 0.5, 0.4),  # A3 - error
        'games/minecraft_detect.wav': (659, 0.25, 0.6),  # E5 - minecraft
        'games/roblox_detect.wav': (784, 0.25, 0.6),  # G5 - roblox
        'games/valorant_detect.wav': (880, 0.25, 0.6),  # A5 - valorant
    }

    print("🎵 Generating medieval sound effects...")

    for filename, params in sound_params.items():
        full_path = sounds_dir / filename
        full_path.parent.mkdir(parents=True, exist_ok=True)

        if isinstance(params[0], tuple) or (isinstance(params, tuple) and len(params) > 0 and isinstance(params[0], tuple)):
            # Handle sequences (like fanfare)
            import numpy as _np
            combined_data = _np.array([], dtype=_np.int16)
            for freq, duration, volume in params:
                wave_data = generate_medieval_sound(freq, duration, volume)
                combined_data = _np.concatenate((combined_data, wave_data))
            save_sound(str(full_path), combined_data)
        else:
            freq, duration, volume = params
            wave_data = generate_medieval_sound(freq, duration, volume)
            save_sound(str(full_path), wave_data)

        print(f"✅ Generated: {filename}")

    print("🎵 All medieval sounds generated!")


if __name__ == "__main__":
    generate_all_sounds()

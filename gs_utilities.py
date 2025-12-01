import subprocess
import pathlib
import os

def create_english_list(array: list[str]) -> str:
    if len(array) == 1:
        return array[0]
    if len(array) == 2:
        return " and ".join(array)


    joined_array = ", ".join(array)
    split_list = joined_array.rsplit(", ", 1)
    return ", and ".join(split_list)

def print_clear():
    os.system("cls" if os.name == "nt" else "clear")

def play_sound(sound: str|bytes, volume: int = 100) -> None:
    current_filepath = pathlib.Path(__file__).parent.resolve()
    FFPLAY_PATH = current_filepath / "binaries/ffplay"

    is_filepath = type(sound) == str
    if is_filepath and not os.path.isfile(sound):
        raise Exception("Filepath does not exist.")

    ffplay_sound_argument = "-"
    subprocess_input = sound

    if is_filepath:
        ffplay_sound_argument = sound
        subprocess_input = None

    ffplay_command = [
        FFPLAY_PATH,
        "-nodisp",
        "-autoexit",
        ffplay_sound_argument,
        "-volume",
        str(volume)
    ]

    subprocess.run(
        ffplay_command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.STDOUT,
        input=subprocess_input
    )
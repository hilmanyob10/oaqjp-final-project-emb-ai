"""Run every check in the course lab and save the real terminal output.

Run from the repository root inside the Skills Network lab:
    python3 submission/capture_outputs.py
"""
import code
import contextlib
import io
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent


def save(name, text):
    """Print the output and save it under the file name the course asks for."""
    (HERE / name).write_text(text, encoding="utf-8")
    print(f"===== {name} =====\n{text}")


def run_shell_session(folder, lines):
    """Execute the lines in a Python console and return the transcript."""
    for module in [m for m in sys.modules if m.lower().startswith("emotion")]:
        del sys.modules[module]
    sys.path.insert(0, str(folder))
    output = io.StringIO()
    console = code.InteractiveConsole()
    try:
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            for line in lines:
                print(f">>> {line}")
                console.push(line)
    finally:
        sys.path.remove(str(folder))
    return output.getvalue()


def run_command(display, args):
    """Run a command and return it with its combined output."""
    done = subprocess.run(
        [sys.executable, *args], cwd=ROOT, text=True, check=False,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    return f"$ {display}\n{done.stdout}"


def main():
    """Capture the outputs for tasks 2b, 3b, 4b, 5b and 8b."""
    stages = (
        ("2a_emotion_detection.py", "2b_application_creation",
         "I love this new technology."),
        ("3a_output_formatting.py", "3b_formatted_output_test",
         "I am so happy I am doing this"),
    )
    for source, target, statement in stages:
        with tempfile.TemporaryDirectory() as folder:
            shutil.copy(HERE / source, pathlib.Path(folder, "emotion_detection.py"))
            save(target, run_shell_session(folder, [
                "from emotion_detection import emotion_detector",
                f'emotion_detector("{statement}")',
            ]))

    save("4b_packaging_test", run_shell_session(ROOT, [
        "from EmotionDetection import emotion_detector",
        'emotion_detector("I hate working long hours")',
    ]))
    save("5b_unit_testing_result", run_command(
        "python3 test_emotion_detection.py -v", ["test_emotion_detection.py", "-v"]))
    save("8b_static_code_analysis", run_command(
        "python3 -m pylint server.py", ["-m", "pylint", "server.py"]))


if __name__ == "__main__":
    main()

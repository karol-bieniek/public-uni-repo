from Ball_Display import OptimizedDisplay
import subprocess
from InputSaver import InputSaver
import os
from pathlib import Path
import shutil


PROJECT_ROOT = Path(__file__).resolve().parent.parent
BUILD_DIR = PROJECT_ROOT / "build"


def get_input():
    input = InputSaver()
    input.run()


def main():
    window = OptimizedDisplay()
    window.run()


def configure_cpp_project():
    cmake_cache = BUILD_DIR / "CMakeCache.txt"
    if cmake_cache.exists():
        with cmake_cache.open("r", encoding="utf-8") as cache_file:
            cache_content = cache_file.read()
        home_directory_entry = (
            f"CMAKE_HOME_DIRECTORY:INTERNAL={PROJECT_ROOT}"
        )
        if home_directory_entry not in cache_content:
            print("Python: Wykryto niezgodny cache CMake. Czyszczę katalog build...")
            shutil.rmtree(BUILD_DIR)

    subprocess.run(
        ["cmake", "-S", str(PROJECT_ROOT), "-B", str(BUILD_DIR)],
        check=True
    )


if __name__ == "__main__":
    os.chdir(PROJECT_ROOT)
    print("Python: Kompiluję C++...")
    configure_cpp_project()
    subprocess.run(["cmake", "--build", str(BUILD_DIR)], check=True)
    get_input()
    print("Python: Uruchamiam C++...")
    subprocess.run([str(BUILD_DIR / "src" / "BallSimulator")], check=True)
    print("Python: Uruchamiam Pythona...")
    main()
    for file in ["data/infection.png", "data/simulator.csv", "data/init.txt"]:
        try:
            os.remove(file)
        except FileNotFoundError:
            pass

#!/usr/bin/env python3
import os
import subprocess

MEDIA_EXTS = (
    ".mp4", ".mov", ".mkv", ".avi", ".webm",
    ".mp3", ".wav", ".aac", ".m4a", ".flac"
)

def list_media_files():
    return [f for f in os.listdir() if f.lower().endswith(MEDIA_EXTS)]

def get_duration(path):
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True
        )
        return round(float(result.stdout.strip()), 2)
    except:
        return "Unknown"

def file_size(path):
    try:
        size_bytes = os.path.getsize(path)
        return round(size_bytes / (1024 * 1024), 2)
    except:
        return "Unknown"

def convert_file(input_file, output_file, resolution):
    for attempt in range(2):
        try:
            subprocess.run([
                "ffmpeg", "-y",
                "-i", input_file,
                "-vf", f"scale={resolution}",
                "-c:v", "libx264",
                "-c:a", "aac",
                output_file
            ], check=True)
            return True
        except subprocess.CalledProcessError:
            continue
    return False

def main():
    print("== Media Files Found ==")
    files = list_media_files()
    if not files:
        print("No media files found in this folder.")
        return

    for i, f in enumerate(files, start=1):
        print(f"{i}. {f}")

    choice = input("\nChoose your file with selection: ")
    try:
        index = int(choice) - 1
        if index < 0 or index >= len(files):
            raise Exception
    except:
        print("Invalid selection.")
        return

    input_file = files[index]

    print("\n== Select Quality ==")
    print("1. Low (144p)")
    print("2. Medium (360p)")
    print("3. High (720p)")
    print("4. Full HD (1080p)")
    print("5. 2K (1440p)")
    print("6. 4K Ultra (2160p)")

    q = input("Choose quality: ")
    quality_map = {
        "1": "256x144",
        "2": "640x360",
        "3": "1280x720",
        "4": "1920x1080",
        "5": "2560x1440",
        "6": "3840x2160"
    }
    if q not in quality_map:
        print("Invalid quality.")
        return
    resolution = quality_map[q]

    base = os.path.splitext(input_file)[0]
    output_file = base + ".mp4"
    if os.path.exists(output_file) and output_file == input_file:
        output_file = base + "_converted.mp4"

    full_dir = os.getcwd()
    input_full = os.path.join(full_dir, input_file)
    output_full = os.path.join(full_dir, output_file)

    success = convert_file(input_file, output_file, resolution)

    if not success:
        print("\nCannot convert. Convert failed :(")
        return

    input_duration = get_duration(input_full)
    output_duration = get_duration(output_full)
    input_size = file_size(input_full)
    output_size = file_size(output_full)

    print("\n== File Information ==")
    print(f"Original file: {input_full}")
    print(f"Duration: {input_duration} seconds")
    print(f"Size: {input_size} MB\n")
    print(f"Converted file: {output_full}")
    print(f"Resolution: {resolution}")
    print(f"Duration: {output_duration} seconds")
    print(f"Size: {output_size} MB")

if __name__ == "__main__":
    main()

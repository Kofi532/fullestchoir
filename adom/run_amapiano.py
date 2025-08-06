import os
import json
import time
import librosa
import soundfile as sf
import os
import json
from pathlib import Path
import os
import shutil


# Folder path to check
folder_path = "/home/kofi532/asedachorale/adom/amapiano songs/more_amapiano"

try:
    # Check if folder exists
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist!")
        exit()

    # Check if folder is empty
    if not os.listdir(folder_path):
        print("Folder is empty! Performing task...")




        # Load the original file
        with open('/home/kofi532/asedachorale/adom/amapiano.js', 'r') as f:
            data = f.read()

        # Extract and parse the JSON part
        start_idx = data.find('[')
        end_idx = data.rfind(']') + 1
        audio_matches = json.loads(data[start_idx:end_idx])

        # Update file names
        for match in audio_matches:
            match['file_name'] = match['file_name'].replace('_amplitudes.txt', '.txt').replace('_amplitudes', '')

        # Reconstruct the JS file
        updated_data = f"const audioMatches = {json.dumps(audio_matches, indent=4)};"

        # Write back to the original file
        with open('/home/kofi532/asedachorale/adom/amapiano.js', 'w') as f:
            f.write(updated_data)

        print("Original file updated successfully!")






        def convert_time_to_seconds(time_str):
            """Convert time string in format 'M:SS.mmm' to seconds."""
            minutes, rest = time_str.split(':')
            seconds, milliseconds = rest.split('.')
            return int(minutes) * 60 + int(seconds) + float(milliseconds) / 1000

        def process_audio_matches(audio_matches, input_dir, output_dir):
            """
            Process audio matches from the JSON structure and trim MP3 files accordingly.

            Args:
                audio_matches (list): List of audio match dictionaries from the JSON file
                input_dir (str): Directory where input MP3 files are located
                output_dir (str): Directory where trimmed segments will be saved
            """
            # Create output directory if it doesn't exist
            os.makedirs(output_dir, exist_ok=True)

            for match in audio_matches:
                # Convert .txt to .mp3 for the filename
                mp3_filename = match['file_name'].replace('.txt', '.mp3')
                input_path = os.path.join(input_dir, mp3_filename)

                # Skip if file doesn't exist
                if not os.path.exists(input_path):
                    print(f"File not found: {input_path}")
                    continue

                # Get base filename without extension
                base_filename = Path(mp3_filename).stem

                # Convert time intervals to seconds
                intervals = []
                for m in match['matches']:
                    start = convert_time_to_seconds(m['start'])
                    end = convert_time_to_seconds(m['end'])
                    intervals.append((start, end))

                # Trim the MP3 file
                trim_mp3(input_path, output_dir, intervals, base_filename)

        def trim_mp3(input_path, output_dir, intervals, base_filename):
            """
            Trim an MP3 file into segments without using ffmpeg.

            Args:
                input_path (str): Path to the input MP3 file.
                output_dir (str): Directory where trimmed segments will be saved.
                intervals (list of tuples): List of (start_time, end_time) in seconds.
                base_filename (str): Base filename to use for output segments.
            """
            # Load the audio file
            y, sr = librosa.load(input_path, sr=None)  # sr=None to preserve original sample rate

            # Trim and save each segment
            for i, (start, end) in enumerate(intervals, 1):
                start_sample = int(start * sr)
                end_sample = int(end * sr)

                # Ensure end_sample does not exceed audio length
                end_sample = min(end_sample, len(y))

                # Extract segment
                segment = y[start_sample:end_sample]

                # Save segment with original filename prefix
                output_path = os.path.join(output_dir, f"{base_filename}_segment_{i}.mp3")
                sf.write(output_path, segment, sr, format="MP3")
                print(f"Saved: {output_path} ({start}s to {end}s)")

        def load_audio_matches(json_path):
            """Load audio matches from a JSON file."""
            with open(json_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Remove the variable declaration to make it valid JSON
                json_content = content.replace('const audioMatches =', '').strip().rstrip(';')
                return json.loads(json_content)

        if __name__ == "__main__":
            # Path to the JSON file with audio matches
            json_path = r"/home/kofi532/asedachorale/adom/amapiano.js"

            # Directory where the MP3 files are located
            input_dir = r"/home/kofi532/asedachorale/adom/amapiano songs"

            # Directory where trimmed segments will be saved
            output_dir = r"/home/kofi532/asedachorale/adom/amapiano songs/more_amapiano"

            # Load audio matches from JSON file
            audio_matches = load_audio_matches(json_path)

            # Process all audio matches
            process_audio_matches(audio_matches, input_dir, output_dir)


        time.sleep(8000)


        def clear_file_content(file_path):
            """Clear the content of a file without deleting the file itself"""
            try:
                with open(file_path, 'w') as file:
                    file.truncate()
                print(f"Successfully cleared content of: {file_path}")
            except Exception as e:
                print(f"Error clearing file {file_path}: {e}")

        def clear_directory(directory_path):
            """Delete all contents of a directory without deleting the directory itself"""
            try:
                for filename in os.listdir(directory_path):
                    file_path = os.path.join(directory_path, filename)
                    try:
                        if os.path.isfile(file_path) or os.path.islink(file_path):
                            os.unlink(file_path)
                        elif os.path.isdir(file_path):
                            shutil.rmtree(file_path)
                    except Exception as e:
                        print(f"Failed to delete {file_path}. Reason: {e}")
                print(f"Successfully cleared directory: {directory_path}")
            except Exception as e:
                print(f"Error clearing directory {directory_path}: {e}")

        # File and directory paths
        file_to_clear = r"/home/kofi532/asedachorale/adom/amapiano.js"
        directory_to_clear = r"/home/kofi532/asedachorale/adom/amapiano songs/more_amapiano"

        # Clear the file content
        if os.path.exists(file_to_clear):
            clear_file_content(file_to_clear)
        else:
            print(f"File not found: {file_to_clear}")

        # Clear the directory content
        if os.path.exists(directory_to_clear):
            clear_directory(directory_to_clear)
        else:
            print(f"Directory not found: {directory_to_clear}")




        print("Task completed successfully!")
    else:
        print("Folder is not empty. No action taken.")

except Exception as e:
    print(f"An error occurred: {e}")




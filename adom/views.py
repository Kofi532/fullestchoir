from django.shortcuts import render
from music21 import note, stream, tempo, configure, chord, converter
import re
import music21
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.shortcuts import redirect
from django.http import HttpResponse
import os
# from fuzzywuzzy import fuzz
# import fluidsynth
from IPython.display import display, Audio
from midi2audio import FluidSynth
from django.http import FileResponse
from django.views import View
from pydub import AudioSegment
import random
import string
from django.shortcuts import render
import mido
import base64
# from .models import NoteList
import pandas as pd
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.views.decorators.csrf import csrf_exempt
import time
from collections import Counter
from typing import List
import json
from django.http import HttpResponse
from django.contrib.sitemaps.views import sitemap

# "/home/kofi532/asedachorale/adom/templates/lyrics"
# "/home/kofi532/asedachorale"
# "/home/kofi532/asedachorale"
# "C:\Users\Asamoah\Desktop\kofi\aseda_a"
#"/home/kofi532/asedachorale/adom"

@csrf_exempt  # Only for demonstration purposes, not recommended for production
def handle_click_presby(request):
    lists = list(range(1, 1001))
    directory = r"adom\templates\lyrics_presby"
    kpo = []

    with os.scandir(directory) as entries:
        for entry in entries:
            if entry.is_file():
                kpo.append(entry.name)
    file_list = kpo

    # Remove '.html' from each element in the list
    file_list = [file_name.replace('.html', '') for file_name in file_list]
    def rearrange_list(input_list):
        def extract_integer(s):
            # Extracts the integer part from the string
            num = ''
            for char in s:
                if char.isdigit():
                    num += char
                else:
                    break
            return int(num) if num else None

        # Custom sorting function based on extracted integers
        def sort_key(elem):
            return extract_integer(elem)

        # Sort the list based on extracted integers
        sorted_list = sorted(input_list, key=sort_key)
        return sorted_list

    # Example list
    original_list = file_list

    # Rearrange the list
    rearranged_list = rearrange_list(original_list)
    lists = rearranged_list
    with os.scandir(directory) as entries:
        for entry in entries:
            if entry.is_file():
                kpo.append(entry.name)

    value_to_retrieve = request.GET.get('value_to_pass', None)
    print('hard')
    print(value_to_retrieve)
    if value_to_retrieve is not None:
        clicked_value = value_to_retrieve
        request.session['clicked_value'] = clicked_value
        # return JsonResponse({'status': 'success'})
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/tunes_ang/{clicked_value}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)

        return render(request, 'lyrics_presby/'+str(clicked_value)+'.html', {'lists': lists, 'clicked_value':clicked_value})

    if request.method == 'POST':
        clicked_value = request.POST.get('num')
        request.session['clicked_value'] = clicked_value
        print(clicked_value)  # For demonstration, you can use this value as needed


        # return JsonResponse({'status': 'success'})
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        # try:
        path = f"/home/kofi532/asedachorale/adom/templates/tunes_ang/{clicked_value}.xml"

        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)

        # except:
        #     return render(request, 'sorry.html', {'lists': lists})
        return render(request, 'lyrics_presby/'+str(clicked_value)+'.html', {'lists': lists, 'clicked_value':clicked_value, 'midi_messages':midi_messages})
        # return render(request, 'lyricshtml', {'lists': lists})
        # return redirect('landing_page', value_one=first_value)
    return render(request, 'base_presby.html', {'lists': lists})

    # return redirect('landing_page') + f'?value_one={first_value}'





@csrf_exempt  # Only for demonstration purposes, not recommended for production
def handle_click_ang(request):
    lists = list(range(1, 1001))
    directory = r"adom\templates\lyrics_ang"
    kpo = []

    with os.scandir(directory) as entries:
        for entry in entries:
            if entry.is_file():
                kpo.append(entry.name)
    file_list = kpo

    # Remove '.html' from each element in the list
    file_list = [file_name.replace('.html', '') for file_name in file_list]
    def rearrange_list(input_list):
        def extract_integer(s):
            # Extracts the integer part from the string
            num = ''
            for char in s:
                if char.isdigit():
                    num += char
                else:
                    break
            return int(num) if num else None

        # Custom sorting function based on extracted integers
        def sort_key(elem):
            return extract_integer(elem)

        # Sort the list based on extracted integers
        sorted_list = sorted(input_list, key=sort_key)
        return sorted_list

    # Example list
    original_list = file_list

    # Rearrange the list
    rearranged_list = rearrange_list(original_list)
    lists = rearranged_list
    with os.scandir(directory) as entries:
        for entry in entries:
            if entry.is_file():
                kpo.append(entry.name)

    value_to_retrieve = request.GET.get('value_to_pass', None)
    print('hard')
    print(value_to_retrieve)
    if value_to_retrieve is not None:
        clicked_value = value_to_retrieve
        request.session['clicked_value'] = clicked_value
        # return JsonResponse({'status': 'success'})
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/tunes_ang/{clicked_value}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)

        return render(request, 'lyrics_ang/'+str(clicked_value)+'.html', {'lists': lists, 'clicked_value':clicked_value})

    if request.method == 'POST':
        clicked_value = request.POST.get('num')
        request.session['clicked_value'] = clicked_value
        print(clicked_value)  # For demonstration, you can use this value as needed


        # return JsonResponse({'status': 'success'})
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        # try:
        path = f"/home/kofi532/asedachorale/adom/templates/tunes_ang/{clicked_value}.xml"

        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)

        # except:
        #     return render(request, 'sorry.html', {'lists': lists})
        return render(request, 'lyrics_ang/'+str(clicked_value)+'.html', {'lists': lists, 'clicked_value':clicked_value, 'midi_messages':midi_messages})
        # return render(request, 'lyricshtml', {'lists': lists})
        # return redirect('landing_page', value_one=first_value)
    return render(request, 'base_ang.html', {'lists': lists})

    # return redirect('landing_page') + f'?value_one={first_value}'

def handle_click(request):
    lists = list(range(1, 1001))
    directory = r"adom\templates\lyrics_try"
    kpo = []

    with os.scandir(directory) as entries:
        for entry in entries:
            if entry.is_file():
                kpo.append(entry.name)
    file_list = kpo

    # Remove '.html' from each element in the list
    file_list = [file_name.replace('.html', '') for file_name in file_list]
    def rearrange_list(input_list):
        def extract_integer(s):
            # Extracts the integer part from the string
            num = ''
            for char in s:
                if char.isdigit():
                    num += char
                else:
                    break
            return int(num) if num else None
        # Custom sorting function based on extracted integers
        def sort_key(elem):
            return extract_integer(elem)

        # Sort the list based on extracted integers
        sorted_list = sorted(input_list, key=sort_key)
        return sorted_list

    # Example list
    original_list = file_list

    # Rearrange the list
    rearranged_list = rearrange_list(original_list)
    lists = rearranged_list
    with os.scandir(directory) as entries:
        for entry in entries:
            if entry.is_file():
                kpo.append(entry.name)

    value_to_retrieve = request.GET.get('value_to_pass', None)
    print('hard')
    print(value_to_retrieve)
    if value_to_retrieve is not None:
        clicked_value = value_to_retrieve
        request.session['clicked_value'] = clicked_value
        # return JsonResponse({'status': 'success'})
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/tunes/{clicked_value}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)

        return render(request, 'lyrics/'+str(clicked_value)+'.html', {'lists': lists, 'clicked_value':clicked_value})

    if request.method == 'POST':
        clicked_value = request.POST.get('num')
        request.session['clicked_value'] = clicked_value
        print(clicked_value)  # For demonstration, you can use this value as needed


        # return JsonResponse({'status': 'success'})
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        # try:
        path = f"/home/kofi532/asedachorale/adom/templates/tunes/{clicked_value}.xml"

        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)

        # except:
        #     return render(request, 'sorry.html', {'lists': lists})
        return render(request, 'lyrics_try/'+str(clicked_value)+'.html', {'lists': lists, 'clicked_value':clicked_value, 'midi_messages':midi_messages})
        # return render(request, 'lyricshtml', {'lists': lists})
        # return redirect('landing_page', value_one=first_value)
    return render(request, 'base.html', {'lists': lists})



def display_hymn(request):
    def extract_html_file_names(directory):
        # List all files ending with .html
        html_files = [file for file in os.listdir(directory) if file.endswith('.html')]

        # Extract base names without extension
        base_names = [re.match(r'(.+?)\.html', file).group(1) for file in html_files]

        # Sort using a custom key
        def custom_sort_key(name):
            # Split into parts: numbers and non-numbers
            parts = re.split(r'(\d+)', name)
            # Convert numeric parts to integers for correct sorting
            parts = [int(part) if part.isdigit() else part for part in parts]
            return parts

        sorted_base_names = sorted(base_names, key=custom_sort_key)
        return sorted_base_names

    # Example usage:
    directory_path = '/home/kofi532/asedachorale/adom/templates/lyrics' # Replace with your directory path
    html_files_list = extract_html_file_names(directory_path)
    hymn_numbers = html_files_list  # Define the list of hymn numbers
    hymn_number = request.GET.get('hymn_number')


##
    if hymn_number is not None:
        print('there is the')
        print(type(hymn_number))
        print((hymn_number))
        # hymn_number = hymn_number.replace('mhb', '')
        # hymn_number = str(hymn_number)
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        request.session['number_ofhymn'] = 'mhb'+hymn_number

        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/tunes/{hymn_number}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)
        hymn_data = fetch_hymn_from_file(hymn_number)
        # Initialize a list to store notes and rests at each point in time
        notes_and_rests_by_time = []
        notes_and_rests_by_time_ = []

        # Get all the notes, chords, and rests from the score
        all_notes = score.flat.getElementsByClass(music21.note.GeneralNote)

        # Create a dictionary to group elements by their starting offset
        elements_by_offset = {}

        # Iterate through the notes, chords, and rests and group them by offset
        for element in all_notes:
            offset = element.offset
            if offset not in elements_by_offset:
                elements_by_offset[offset] = []
            elements_by_offset[offset].append(element)

        # Sort the offsets in ascending order
        sorted_offsets = sorted(elements_by_offset.keys())

        notss = []

        # Iterate through the sorted offsets and collect notes and rests at each point in time
        for offset in sorted_offsets:
            elements = elements_by_offset[offset]
            notes_and_rests = []
            nots=[]

            for element in elements:
                if isinstance(element, music21.note.Note):
                    pitch = element.pitch
                    parts = re.split(r'(\d+)', str(pitch))
                    modified_item = ''.join(parts)
                    pitch = modified_item
                    notes_and_rests.append(f"{pitch}") # {element.duration.quarterLength}
                    nots.append(f"{pitch} {element.duration.quarterLength}")

                elif isinstance(element, music21.chord.Chord):
                    for chord_note in element:
                        chord_pitch = chord_note.pitch
                        parts = re.split(r'(\d+)', str(chord_pitch))
                        modified_item = ''.join(parts)
                        chord_pitch = modified_item
                        notes_and_rests.append(f"{chord_pitch}") # {chord_note.duration.quarterLength}
                        nots.append(f"{chord_pitch} {chord_note.duration.quarterLength}")

                elif isinstance(element, music21.note.Rest):
                    pass
                    # notes_and_rests.append(f"Rest Duration: {element.duration.quarterLength}")

            notes_and_rests_by_time.append(notes_and_rests)
            notes_and_rests_by_time_.append(nots)
            notes = notes_and_rests_by_time_
#
            data = notes
            # Function to extract note and octave
            def get_note_octave(note):
                parts = note.split()
                note_part = parts[0][:-1]
                octave = int(parts[0][-1])
                return note_part, octave

            # Sort each sublist by octave and then by note alphabetically
            sorted_data = [
                sorted(sublist, key=lambda x: (get_note_octave(x)[1], get_note_octave(x)[0]), reverse=True)
                for sublist in data
            ]

            sorted_data
#
            data = sorted_data
            data = notes_and_rests_by_time_
            # Function to remove duplicates if sublist has more than 4 members
            def remove_excess_duplicates(data):
                new_data = []
                for sublist in data:
                    if len(sublist) > 4:
                        seen = set()
                        filtered = []
                        for item in sublist:
                            if item not in seen:
                                seen.add(item)
                                filtered.append(item)
                            elif len(filtered) < 4:
                                filtered.append(item)
                        new_data.append(filtered[:4])
                    else:
                        new_data.append(sublist)
                return new_data

            result = remove_excess_duplicates(data)
            # print(result)
            notes_and_rests_by_time_ = result
            notes_and_rests_by_time_ = result
        # print('fir the check')
        # print(notes_and_rests_by_time_)
        for sublist in notes:
            if len(sublist) < 4:
                # print("A sublist has fewer than 4 items:", sublist)
                # Create DataFrame
                df = pd.DataFrame(notes, columns=['Note1', 'Note2', 'Note3', 'Note4'])

                # Function to extract duration from note string
                def extract_duration(note):
                    if isinstance(note, str):
                        parts = note.split()
                        if len(parts) == 2 and parts[1].replace('.', '').isdigit():
                            return float(parts[1])
                    return 0.0

                # Add cumulative duration columns
                for col in df.columns:
                    df[col + '_Cumulative'] = df[col].apply(extract_duration).cumsum()

                # Display the updated DataFrame
                # print(df)
                # Get the index of the first sublist with less than 4 members
                index = next((i for i, sublist in enumerate(notes) if len(sublist) < 4), None)
                index = index -1
                # print("Index of the first sublist with less than 4 members:", index)
                # Function to check the next sublist after the given index
                def check_next_sublist_length(notes, index):
                    if index + 1 < len(notes):
                        next_sublist = notes[index + 1]
                        return len(next_sublist) < 4
                    return False

                # Check the next sublist
                has_less_than_4_items = check_next_sublist_length(notes, index)
                # print(f"The next sublist after index {index} has less than 4 items: {has_less_than_4_items}")
                # Retrieve the highest cumulative duration and corresponding column names
                def get_highest_cumulative_info(df, index):
                    if index >= 0:
                        # Get the cumulative duration values for the specified row
                        cumulative_values = df.iloc[index, df.columns.str.endswith('_Cumulative')]
                        # Find the maximum value
                        max_duration = cumulative_values.max()
                        # Get the column names with the maximum value
                        columns_with_max_duration = cumulative_values[cumulative_values == max_duration].index.tolist()
                        return max_duration, columns_with_max_duration
                    return None, []

                # Execute the function
                max_duration, columns_with_max_duration = get_highest_cumulative_info(df, index)

                # print(f"Highest cumulative duration at index {index}: {max_duration}")
                # print("Column names with this highest cumulative duration:", columns_with_max_duration)
                # Define the lists
                list1 = ['Note1_Cumulative', 'Note2_Cumulative', 'Note3_Cumulative', 'Note4_Cumulative']
                list2 = columns_with_max_duration

                # Retrieve members in list1 that are not in list2
                result = [item for item in list1 if item not in list2]

                # print(result)  # Output: ['Note2_Cumulative']

                def replace_cumulative_notes(lst):
                    replacements = {
                        'Note1_Cumulative': 0,
                        'Note2_Cumulative': 1,
                        'Note3_Cumulative': 2,
                        'Note4_Cumulative': 3
                    }

                    return [replacements.get(item, item) for item in lst]

                # Example usage
                input_list = ['Note1_Cumulative', 'Note2_Cumulative', 'Other', 'Note3_Cumulative', 'Note4_Cumulative']
                input_list = result
                output_list = replace_cumulative_notes(input_list)
                original_list =notes[index + 1]
                desired_length = 4

                # Create a new list with '-' as placeholders
                modified_list = ['-'] * desired_length

                # Insert the original list elements at their respective indexes
                indices = output_list

                # Ensure the indices length matches the original_list length
                for i, item in enumerate(original_list):
                    if i < len(indices):
                        modified_list[indices[i]] = item


                # New value to replace notes[6]
                new_value = modified_list
                # Replace the element at index 6
                notes[index+1] = new_value

                # Print the updated list
                aaa = notes.copy()
            else:
                aaa = notes_and_rests_by_time_.copy()

        def note_to_solfa(note, key):
            solfa_mappings = {
            'C major': {
                'C': 'd', 'D': 'r', 'E': 'm', 'F': 'f', 'G': 's',
                'A': 'l', 'B': 't', 'C#': 'di', 'D#': 'ri', 'F#': 'fi',
                'G#': 'si', 'A#': 'li'
            },
            'C# major': {
                'C#': 'd', 'D#': 'r', 'E#': 'm', 'F#': 'f', 'G#': 's',
                'A#': 'l', 'B#': 't', 'D': 'ra', 'F': 'fa', 'A': 'la'
            },
            'B minor': {
                'B': 'd', 'C#': 'r', 'D': 'm', 'E': 'f', 'F#': 's',
                'G': 'l', 'A': 't', 'E#': 'fi', 'A#': 'ti', 'C': 'ma'
            },
            'A minor': {
                'A': 'd', 'B': 'r', 'C': 'm', 'D': 'f', 'E': 's',
                'F': 'l', 'G': 't', 'C#': 'mi', 'D#': 'fi', 'G#': 'te'
            },
            'A major': {
                'A': 'd', 'B': 'r', 'C#': 'm', 'D': 'f', 'E': 's',
                'F#': 'l', 'G#': 't', 'D#': 'fi', 'G': 'le'
            },
            'D minor': {
                'D': 'd', 'E': 'r', 'F': 'm', 'G': 'f', 'A': 's',
                'B-': 'l', 'C': 't', 'E-': 'ri', 'A-': 'se'
            },
            'G minor': {
                'G': 'd', 'A': 'r', 'B-': 'm', 'C': 'f', 'D': 's',
                'E-': 'l', 'F': 't', 'A-': 'fi', 'D#': 'si'
            },
            'G major': {
                'G': 'd', 'A': 'r', 'B': 'm', 'C': 'f', 'D': 's',
                'E': 'l', 'F#': 't', 'F': 'fi', 'C#': 'fi'
            },
            'E- major': {
                'E-': 'd', 'F': 'r', 'G': 'm', 'A-': 'f', 'B-': 's',
                'C': 'l', 'D': 't', 'A': 'se', 'B': 'ma'
            },
            'C minor': {
                'C': 'd', 'D': 'r', 'E-': 'm', 'F': 'f', 'G': 's',
                'A-': 'l', 'B-': 't', 'E': 'mi', 'A': 'li'
            },
            'B- major': {
                'B-': 'd', 'C': 'r', 'D': 'm', 'E-': 'f', 'F': 's',
                'G': 'l', 'A': 't', 'D#': 'ra', 'F#': 'si'
            },
            'A- major': {
                'A-': 'd', 'B-': 'r', 'C': 'm', 'D-': 'f', 'E-': 's',
                'F': 'l', 'G': 't', 'D': 'ma', 'E': 'li'
            },
            'D major': {
                'D': 'd', 'E': 'r', 'F#': 'm', 'G': 'f', 'A': 's',
                'B': 'l', 'C#': 't', 'G#': 'ma', 'E#': 'ri'
            },
            'B- minor': {
                'B-': 'd', 'C': 'r', 'D-': 'm', 'E-': 'f', 'F': 's',
                'G-': 'l', 'A-': 't', 'E': 'mi', 'G': 'fi'
            },
            'F minor': {
                'F': 'd', 'G': 'r', 'A-': 'm', 'B-': 'f', 'C': 's',
                'D-': 'l', 'E-': 't', 'B': 'si', 'G-': 'fi'
            },
            'E minor': {
                'E': 'd', 'F#': 'r', 'G': 'm', 'A': 'f', 'B': 's',
                'C': 'l', 'D': 't', 'A#': 'li', 'G#': 'si'
            },
            'F major': {
                'F': 'd', 'G': 'r', 'A': 'm', 'B-': 'f', 'C': 's',
                'D': 'l', 'E': 't', 'C#': 'fi', 'G#': 'le'
            },
            'E major': {
                'E': 'd', 'F#': 'r', 'G#': 'm', 'A': 'f', 'B': 's',
                'C#': 'l', 'D#': 't', 'A#': 'li', 'B#': 'si'
            }
        }

            mapping = solfa_mappings[key]
            if note == '-':
                return '-'
            note_name, duration = note.split()
            note_name = note_name[:-1]  # Remove the octave number
            solfa = mapping.get(note_name, note_name)
            return f"{solfa} {duration}"

        notes_ = notes
        # Get the key signature
        key_signature = score.analyze('key')

    #
        def capitalize_first_letter(s):
            if s and s[0].islower():
                return s[0].upper() + s[1:]
            return s

        # Example usage
        strin = str(key_signature)
        capitalized_string = capitalize_first_letter(strin)
        music_key = capitalized_string
#
        print(f"The key of the piece is: {key_signature}")
        solfa_notes = [[note_to_solfa(note, key=capitalized_string) for note in chord] for chord in notes_]
        chords = []
        for chord in solfa_notes:
            chords.append(chord)
        notes = chords

        # Remove sublists with all members being '-'
        filtered_notes = [sublist for sublist in notes if sublist.count('-') < 4]

        filtered_notes
        new_data = filtered_notes.copy()
        data = [(index + 1, *row) for index, row in enumerate(new_data)]
        tempo = request.GET.get('tempo','1x')

        selected_voice_part = request.GET.get('voice_part')
        if selected_voice_part:
            if selected_voice_part == 'All':
                pass
            else:
                if tempo:
                    tempo_map = {
                        '1x':1,
                        '3x': 0.60,
                        '2x': 0.85,
                        '-2x': 1.30,
                        '-3x': 1.50,
                    }

                    tempo_num = tempo_map.get(tempo)
                    request.session['tempo_num'] = tempo_num
                else:
                    tempo_num = 1
                voice_map = {
                    'Soprano': 0,
                    'Alto': 1,
                    'Tenor': 2,
                    'Bass': 3
                }

                kogi = selected_voice_part
                voice_num = voice_map.get(kogi)


                # Given music notes
                try:
                    music_notes = notes_
                    # print(music_notes)
                except NameError:
                    music_notes = notes_.copy()
                    print(f'music notes are except {music_notes}')
                note_a = music_notes
                # Remove empty sublists
                filtered_notes = [sublist for sublist in note_a if sublist]

                music_notes = filtered_notes.copy()
                print('Ongoing')
                print(music_notes)
                # Create a stream
                melody = stream.Stream()

                # Extract and add the first note from each sublist
                for sublist in music_notes:
                    note_str = sublist[voice_num]  # First member of each sublist
                    if note_str == '-':
                        pass
                    else:

                        pitch, duration = note_str.split()  # Split into pitch and duration
                        duration = float(duration)  # Convert duration to float
                        # Create a note object and add it to the stream
                        n = note.Note(pitch)
                        n.quarterLength = duration*tempo_num
                        melody.append(n)

                # Show (and play) the stream
                # melody.show('midi')

                def generate_random_word():
                    letters = string.ascii_lowercase
                    return ''.join(random.choice(letters) for _ in range(4))

                random_word = generate_random_word()
                midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
                # score.write('midi', fp=midi_file_path)
                request.session['random_word'] = random_word
                midi_messages = 1
                path = f"/home/kofi532/asedachorale/adom/templates/tunes/{hymn_number}.xml"
                # score = music21.converter.parse(path)
                melody.write('midi', fp=midi_file_path)
                # hymn_data = fetch_hymn_from_file_ang(hymn_number)


        if hymn_data:
            hymn_data = re.sub(r'(?<!HYMN\s)(\d+)(?=\s)', r'<br><br> \1', hymn_data)
            aa = type(hymn_data)
            # Retrieve the AudioRecord for the given hymn_number and logged-in user, if it exists
            random_letters = None
            # print(f"1this is the randomess {hymn_number}")
            if request.user.is_authenticated:
                # print('hemmy')
                try:
                    audio_record = AudioRecord.objects.get(user=request.user, hymn_number='mhb'+hymn_number)
                    random_letters = audio_record.random_letters
                    request.session['hymn_number'] = 'mhb'+hymn_number
                    request.session['random_letters'] = random_letters
                    # print(f"this is the randomess {random_letters}")
                except AudioRecord.DoesNotExist:
                    random_letters = None
                return render(request, 'hymn_display.html', {'hymn_number':hymn_number, 'hymn_data': hymn_data, 'random_letters':random_letters, 'data':data, 'music_key': music_key, 'selected_voice_part': selected_voice_part, 'hymn_numbers': hymn_numbers})
            return render(request, 'hymn_display.html', {'hymn_number':hymn_number, 'hymn_data': hymn_data, 'data':data, 'music_key': music_key, 'selected_voice_part': selected_voice_part, 'hymn_numbers': hymn_numbers})
        else:
            return render(request, 'hymn_display.html', {'error_message': 'Hymn not found.', 'hymn_numbers': hymn_numbers})
    else:
        return render(request, 'hymn_display.html', {'error_message': 'Please select or enter a hymn number.', 'hymn_numbers': hymn_numbers})


def fetch_hymn_from_file(hymn_number):
    file_path = "/home/kofi532/asedachorale/adom/templates/mbh.txt"  # Adjust this path as per your file location
    with open(file_path, 'r') as f:
        hymn_found = False
        hymn_lines = []
        current_stanza = []
        for line in f:
            stripped_line = line.strip()
            if stripped_line == f'HYMN {hymn_number}':
                hymn_found = True
                hymn_lines.append(f'HYMN {hymn_number}')
            elif hymn_found and stripped_line.startswith('HYMN'):
                break
            elif hymn_found:
                if stripped_line and stripped_line[0].isdigit() and stripped_line[1] == ' ':
                    if current_stanza:
                        hymn_lines.append(' '.join(current_stanza).strip())
                        current_stanza = [stripped_line]
                    else:
                        current_stanza.append(stripped_line)
                else:
                    current_stanza.append(stripped_line)
        if current_stanza:
            hymn_lines.append(' '.join(current_stanza).strip())

        if hymn_lines:
            formatted_hymn = '\n\n'.join([f'<p>{line}</p>' for line in hymn_lines])
            return formatted_hymn
        else:
            return None


def display_hymn_angg(request):
    def extract_html_file_names(directory):
        # List all files ending with .html
        html_files = [file for file in os.listdir(directory) if file.endswith('.html')]

        # Extract base names without extension
        base_names = [re.match(r'(.+?)\.html', file).group(1) for file in html_files]

        # Sort using a custom key
        def custom_sort_key(name):
            # Split into parts: numbers and non-numbers
            parts = re.split(r'(\d+)', name)
            # Convert numeric parts to integers for correct sorting
            parts = [int(part) if part.isdigit() else part for part in parts]
            return parts

        sorted_base_names = sorted(base_names, key=custom_sort_key)
        return sorted_base_names

    # Example usage:
    directory_path = "/home/kofi532/asedachorale/adom/templates/lyrics_ang" # Replace with your directory path
    html_files_list = extract_html_file_names(directory_path)
    hymn_numbers = html_files_list  # Define the list of hymn numbers
    hymn_number = request.GET.get('hymn_number')

    if hymn_number:
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/anglican_tunes/{hymn_number}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)
        hymn_data = fetch_hymn_from_file_ang(hymn_number)

#

#
        # Initialize a list to store notes and rests at each point in time
        notes_and_rests_by_time = []
        notes_and_rests_by_time_ = []

        # Get all the notes, chords, and rests from the score
        all_notes = score.flat.getElementsByClass(music21.note.GeneralNote)

        # Create a dictionary to group elements by their starting offset
        elements_by_offset = {}

        # Iterate through the notes, chords, and rests and group them by offset
        for element in all_notes:
            offset = element.offset
            if offset not in elements_by_offset:
                elements_by_offset[offset] = []
            elements_by_offset[offset].append(element)

        # Sort the offsets in ascending order
        sorted_offsets = sorted(elements_by_offset.keys())

        notss = []

        # Iterate through the sorted offsets and collect notes and rests at each point in time
        for offset in sorted_offsets:
            elements = elements_by_offset[offset]
            notes_and_rests = []
            nots=[]

            for element in elements:
                if isinstance(element, music21.note.Note):
                    pitch = element.pitch
                    parts = re.split(r'(\d+)', str(pitch))
                    modified_item = ''.join(parts)
                    pitch = modified_item
                    notes_and_rests.append(f"{pitch}") # {element.duration.quarterLength}
                    nots.append(f"{pitch} {element.duration.quarterLength}")

                elif isinstance(element, music21.chord.Chord):
                    for chord_note in element:
                        chord_pitch = chord_note.pitch
                        parts = re.split(r'(\d+)', str(chord_pitch))
                        modified_item = ''.join(parts)
                        chord_pitch = modified_item
                        notes_and_rests.append(f"{chord_pitch}") # {chord_note.duration.quarterLength}
                        nots.append(f"{chord_pitch} {chord_note.duration.quarterLength}")

                elif isinstance(element, music21.note.Rest):
                    pass
                    # notes_and_rests.append(f"Rest Duration: {element.duration.quarterLength}")

            notes_and_rests_by_time.append(notes_and_rests)
            notes_and_rests_by_time_.append(nots)
            notes = notes_and_rests_by_time_

            data = notes_and_rests_by_time_
            copy_notes = notes_and_rests_by_time_.copy()
            data = notes
            # Function to extract note and octave
            def get_note_octave(note):
                parts = note.split()
                note_part = parts[0][:-1]
                octave = int(parts[0][-1])
                return note_part, octave

            # Sort each sublist by octave and then by note alphabetically
            sorted_data = [
                sorted(sublist, key=lambda x: (get_note_octave(x)[1], get_note_octave(x)[0]), reverse=True)
                for sublist in data
            ]

            sorted_data
#
            data = sorted_data
            data = notes_and_rests_by_time_
            # Function to remove duplicates if sublist has more than 4 members
            def remove_excess_duplicates(data):
                new_data = []
                for sublist in data:
                    if len(sublist) > 4:
                        seen = set()
                        filtered = []
                        for item in sublist:
                            if item not in seen:
                                seen.add(item)
                                filtered.append(item)
                            elif len(filtered) < 4:
                                filtered.append(item)
                        new_data.append(filtered[:4])
                    else:
                        new_data.append(sublist)
                return new_data

            result = remove_excess_duplicates(data)
            notes_and_rests_by_time_ = result



        for sublist in notes:
            if len(sublist) < 4:
                # print("A sublist has fewer than 4 items:", sublist)
                # Create DataFrame
                df = pd.DataFrame(notes, columns=['Note1', 'Note2', 'Note3', 'Note4'])

                # Function to extract duration from note string
                def extract_duration(note):
                    if isinstance(note, str):
                        parts = note.split()
                        if len(parts) == 2 and parts[1].replace('.', '').isdigit():
                            return float(parts[1])
                    return 0.0

                # Add cumulative duration columns
                for col in df.columns:
                    df[col + '_Cumulative'] = df[col].apply(extract_duration).cumsum()

                # Display the updated DataFrame
                # print(df)
                # Get the index of the first sublist with less than 4 members
                index = next((i for i, sublist in enumerate(notes) if len(sublist) < 4), None)
                index = index -1
                # print("Index of the first sublist with less than 4 members:", index)
                # Function to check the next sublist after the given index
                def check_next_sublist_length(notes, index):
                    if index + 1 < len(notes):
                        next_sublist = notes[index + 1]
                        return len(next_sublist) < 4
                    return False

                # Check the next sublist
                has_less_than_4_items = check_next_sublist_length(notes, index)
                # print(f"The next sublist after index {index} has less than 4 items: {has_less_than_4_items}")
                # Retrieve the highest cumulative duration and corresponding column names
                def get_highest_cumulative_info(df, index):
                    if index >= 0:
                        # Get the cumulative duration values for the specified row
                        cumulative_values = df.iloc[index, df.columns.str.endswith('_Cumulative')]
                        # Find the maximum value
                        max_duration = cumulative_values.max()
                        # Get the column names with the maximum value
                        columns_with_max_duration = cumulative_values[cumulative_values == max_duration].index.tolist()
                        return max_duration, columns_with_max_duration
                    return None, []

                # Execute the function
                max_duration, columns_with_max_duration = get_highest_cumulative_info(df, index)

                # print(f"Highest cumulative duration at index {index}: {max_duration}")
                # print("Column names with this highest cumulative duration:", columns_with_max_duration)
                # Define the lists
                list1 = ['Note1_Cumulative', 'Note2_Cumulative', 'Note3_Cumulative', 'Note4_Cumulative']
                list2 = columns_with_max_duration

                # Retrieve members in list1 that are not in list2
                result = [item for item in list1 if item not in list2]

                print(result)  # Output: ['Note2_Cumulative']

                def replace_cumulative_notes(lst):
                    replacements = {
                        'Note1_Cumulative': 0,
                        'Note2_Cumulative': 1,
                        'Note3_Cumulative': 2,
                        'Note4_Cumulative': 3
                    }

                    return [replacements.get(item, item) for item in lst]

                # Example usage
                input_list = ['Note1_Cumulative', 'Note2_Cumulative', 'Other', 'Note3_Cumulative', 'Note4_Cumulative']
                input_list = result
                output_list = replace_cumulative_notes(input_list)
                # print(output_list)
                original_list =notes[index + 1]
                desired_length = 4

                # Create a new list with '-' as placeholders
                modified_list = ['-'] * desired_length

                # Insert the original list elements at their respective indexes
                indices = output_list

                # Ensure the indices length matches the original_list length
                for i, item in enumerate(original_list):
                    if i < len(indices):
                        modified_list[indices[i]] = item

                # print(modified_list)

                # New value to replace notes[6]
                new_value = modified_list
                # Replace the element at index 6
                notes[index+1] = new_value

                # Print the updated list
                # print('kofi')
                # print(notes)
                aaa = notes.copy()
        def note_to_solfa(note, key):
            solfa_mappings = {
            'C major': {
                'C': 'd', 'D': 'r', 'E': 'm', 'F': 'f', 'G': 's',
                'A': 'l', 'B': 't', 'C#': 'di', 'D#': 'ri', 'F#': 'fi',
                'G#': 'si', 'A#': 'li'
            },
            'C# major': {
                'C#': 'd', 'D#': 'r', 'E#': 'm', 'F#': 'f', 'G#': 's',
                'A#': 'l', 'B#': 't', 'D': 'ra', 'F': 'fa', 'A': 'la'
            },
            'B minor': {
                'B': 'd', 'C#': 'r', 'D': 'm', 'E': 'f', 'F#': 's',
                'G': 'l', 'A': 't', 'E#': 'fi', 'A#': 'ti', 'C': 'ma'
            },
            'A minor': {
                'A': 'd', 'B': 'r', 'C': 'm', 'D': 'f', 'E': 's',
                'F': 'l', 'G': 't', 'C#': 'mi', 'D#': 'fi', 'G#': 'te'
            },
            'A major': {
                'A': 'd', 'B': 'r', 'C#': 'm', 'D': 'f', 'E': 's',
                'F#': 'l', 'G#': 't', 'D#': 'fi', 'G': 'le'
            },
            'D minor': {
                'D': 'd', 'E': 'r', 'F': 'm', 'G': 'f', 'A': 's',
                'B-': 'l', 'C': 't', 'E-': 'ri', 'A-': 'se'
            },
            'G minor': {
                'G': 'd', 'A': 'r', 'B-': 'm', 'C': 'f', 'D': 's',
                'E-': 'l', 'F': 't', 'A-': 'fi', 'D#': 'si'
            },
            'G major': {
                'G': 'd', 'A': 'r', 'B': 'm', 'C': 'f', 'D': 's',
                'E': 'l', 'F#': 't', 'F': 'fi', 'C#': 'fi'
            },
            'E- major': {
                'E-': 'd', 'F': 'r', 'G': 'm', 'A-': 'f', 'B-': 's',
                'C': 'l', 'D': 't', 'A': 'se', 'B': 'ma'
            },
            'C minor': {
                'C': 'd', 'D': 'r', 'E-': 'm', 'F': 'f', 'G': 's',
                'A-': 'l', 'B-': 't', 'E': 'mi', 'A': 'li'
            },
            'B- major': {
                'B-': 'd', 'C': 'r', 'D': 'm', 'E-': 'f', 'F': 's',
                'G': 'l', 'A': 't', 'D#': 'ra', 'F#': 'si'
            },
            'A- major': {
                'A-': 'd', 'B-': 'r', 'C': 'm', 'D-': 'f', 'E-': 's',
                'F': 'l', 'G': 't', 'D': 'ma', 'E': 'li'
            },
            'D major': {
                'D': 'd', 'E': 'r', 'F#': 'm', 'G': 'f', 'A': 's',
                'B': 'l', 'C#': 't', 'G#': 'ma', 'E#': 'ri'
            },
            'B- minor': {
                'B-': 'd', 'C': 'r', 'D-': 'm', 'E-': 'f', 'F': 's',
                'G-': 'l', 'A-': 't', 'E': 'mi', 'G': 'fi'
            },
            'F minor': {
                'F': 'd', 'G': 'r', 'A-': 'm', 'B-': 'f', 'C': 's',
                'D-': 'l', 'E-': 't', 'B': 'si', 'G-': 'fi'
            },
            'E minor': {
                'E': 'd', 'F#': 'r', 'G': 'm', 'A': 'f', 'B': 's',
                'C': 'l', 'D': 't', 'A#': 'li', 'G#': 'si'
            },
            'F major': {
                'F': 'd', 'G': 'r', 'A': 'm', 'B-': 'f', 'C': 's',
                'D': 'l', 'E': 't', 'C#': 'fi', 'G#': 'le'
            },
            'E major': {
                'E': 'd', 'F#': 'r', 'G#': 'm', 'A': 'f', 'B': 's',
                'C#': 'l', 'D#': 't', 'A#': 'li', 'B#': 'si'
            }
        }

            mapping = solfa_mappings[key]
            if note == '-':
                return '-'
            note_name, duration = note.split()
            note_name = note_name[:-1]  # Remove the octave number
            solfa = mapping.get(note_name, note_name)
            return f"{solfa} {duration}"

        notes_ = notes
        # Get the key signature
        key_signature = score.analyze('key')
#
        def capitalize_first_letter(s):
            if s and s[0].islower():
                return s[0].upper() + s[1:]
            return s

        # Example usage
        strin = str(key_signature)
        capitalized_string = capitalize_first_letter(strin)
        music_key = capitalized_string
#
        # print(f"The key of the piece is: {key_signature}")
        solfa_notes = [[note_to_solfa(note, key=capitalized_string) for note in chord] for chord in notes_]
        chords = []
        for chord in solfa_notes:
            chords.append(chord)
            # print(chord)
        notes = chords

        # Remove sublists with all members being '-'
        filtered_notes = [sublist for sublist in notes if sublist.count('-') < 4]

        filtered_notes
        new_data = filtered_notes.copy()
        data = [(index + 1, *row) for index, row in enumerate(new_data)]




        selected_voice_part = request.GET.get('voice_part')
        if selected_voice_part:
            if selected_voice_part == 'All':
                pass
            else:


                voice_map = {
                    'Soprano': 0,
                    'Alto': 1,
                    'Tenor': 2,
                    'Bass': 3
                }

                kogi = selected_voice_part
                voice_num = voice_map.get(kogi)

                # print(voice_num)  # Output will be 0

                # print('kpoooooooooo')
                # print(selected_voice_part)
                # Given music notes
                try:
                    music_notes = aaa
                except NameError:
                    music_notes = notes.copy()            # Create a stream
                melody = stream.Stream()

                # Extract and add the first note from each sublist
                for sublist in music_notes:
                    note_str = sublist[voice_num]  # First member of each sublist
                    if note_str == '-':
                        pass
                    else:

                        pitch, duration = note_str.split()  # Split into pitch and duration
                        duration = float(duration)  # Convert duration to float
                        # Create a note object and add it to the stream
                        n = note.Note(pitch)
                        n.quarterLength = duration
                        melody.append(n)

            # Show (and play) the stream
            # melody.show('midi')

            def generate_random_word():
                letters = string.ascii_lowercase
                return ''.join(random.choice(letters) for _ in range(4))

            random_word = generate_random_word()
            midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
            # score.write('midi', fp=midi_file_path)
            request.session['random_word'] = random_word
            midi_messages = 1
            path = f"/home/kofi532/asedachorale/adom/templates/anglican_tuness/{hymn_number}.xml"
            # score = music21.converter.parse(path)
            melody.write('midi', fp=midi_file_path)
            # hymn_data = fetch_hymn_from_file_ang(hymn_number)

#
        if hymn_data:
            hymn_data = re.sub(r'(?<!HYMN\s)(\d+)(?=\s)', r'<br><br> \1', hymn_data)
            aa = type(hymn_data)
            # lol
            print (hymn_number)
            return render(request, 'hymn_display_ang.html', {'hymn_number':hymn_number,'hymn_data': hymn_data, 'selected_voice_part': selected_voice_part,'music_key': music_key,'data':data,  'hymn_numbers': hymn_numbers})
        else:
            return render(request, 'hymn_display_ang.html', {'error_message': 'Hymn not found.', 'hymn_numbers': hymn_numbers})
    else:
        return render(request, 'hymn_display_ang.html', {'error_message': 'Please select or enter a hymn number.', 'hymn_numbers': hymn_numbers})


def fetch_hymn_from_file_ang(hymn_number):
    file_path = "/home/kofi532/asedachorale/adom/templates/ang.txt"  # Adjust this path as per your file location
    with open(file_path, 'r') as f:
        hymn_found = False
        hymn_lines = []
        current_stanza = []
        for line in f:
            stripped_line = line.strip()
            if stripped_line == f'HYMN {hymn_number}':
                hymn_found = True
                hymn_lines.append(f'HYMN {hymn_number}')
            elif hymn_found and stripped_line.startswith('HYMN'):
                break
            elif hymn_found:
                if stripped_line and stripped_line[0].isdigit() and stripped_line[1] == ' ':
                    if current_stanza:
                        hymn_lines.append(' '.join(current_stanza).strip())
                        current_stanza = [stripped_line]
                    else:
                        current_stanza.append(stripped_line)
                else:
                    current_stanza.append(stripped_line)
        if current_stanza:
            hymn_lines.append(' '.join(current_stanza).strip())

        if hymn_lines:
            formatted_hymn = '\n\n'.join([f'<p>{line}</p>' for line in hymn_lines])
            return formatted_hymn
        else:
            return None


def display_hymn_presby(request):
    def extract_html_file_names(directory):
        # List all files ending with .html
        html_files = [file for file in os.listdir(directory) if file.endswith('.html')]

        # Extract base names without extension
        base_names = [re.match(r'(.+?)\.html', file).group(1) for file in html_files]

        # Sort using a custom key
        def custom_sort_key(name):
            # Split into parts: numbers and non-numbers
            parts = re.split(r'(\d+)', name)
            # Convert numeric parts to integers for correct sorting
            parts = [int(part) if part.isdigit() else part for part in parts]
            return parts

        sorted_base_names = sorted(base_names, key=custom_sort_key)
        return sorted_base_names

    # Example usage:
    directory_path = '/home/kofi532/asedachorale/adom/templates/lyrics_presby' # Replace with your directory path
    html_files_list = extract_html_file_names(directory_path)
    hymn_numbers = html_files_list  # Define the list of hymn numbers
    hymn_number = request.GET.get('hymn_number')

    if hymn_number:
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        # path = f"/home/kofi532/asedachorale/adom/templates/tunes_presby/{hymn_number}.xml"
        # score = music21.converter.parse(path)
        # score.write('midi', fp=midi_file_path)
        hymn_data = fetch_hymn_from_file_presby(hymn_number)
        if hymn_data:
            hymn_data = re.sub(r'(?<!HYMN\s)(\d+)(?=\s)', r'<br><br> \1', hymn_data)
            aa = type(hymn_data)
            # lol
            return render(request, 'hymn_display_presby.html', {'hymn_data': hymn_data, 'hymn_numbers': hymn_numbers})
        else:
            return render(request, 'hymn_display_presby.html', {'error_message': 'Hymn not found.', 'hymn_numbers': hymn_numbers})
    else:
        return render(request, 'hymn_display_presby.html', {'error_message': 'Please select or enter a hymn number.', 'hymn_numbers': hymn_numbers})

# def fetch_hymn_from_file_presby(hymn_number):
#     file_path = "/home/kofi532/asedachorale/adom/templates/presby.txt"  # Adjust this path as per your file location
#     with open(file_path, 'r') as f:
#         hymn_found = False
#         hymn_lines = []
#         current_stanza = []
#         for line in f:
#             stripped_line = line.strip()
#             if stripped_line == f'HYMN {hymn_number}':
#                 hymn_found = True
#                 hymn_lines.append(f'HYMN {hymn_number}')
#             elif hymn_found and stripped_line.startswith('HYMN'):
#                 break
#             elif hymn_found:
#                 if stripped_line and stripped_line[0].isdigit() and stripped_line[1] == ' ':
#                     if current_stanza:
#                         hymn_lines.append(' '.join(current_stanza).strip())
#                         current_stanza = [stripped_line]
#                     else:
#                         current_stanza.append(stripped_line)
#                 else:
#                     current_stanza.append(stripped_line)
#         if current_stanza:
#             hymn_lines.append(' '.join(current_stanza).strip())

#         if hymn_lines:
#             formatted_hymn = '\n\n'.join([f'<p>{line}</p>' for line in hymn_lines])
#             return formatted_hymn
#         else:
#             return None

def fetch_hymn_from_file_presby(hymn_number):
    file_path = "/home/kofi532/asedachorale/adom/templates/presby.txt"  # Adjust this path as per your file location
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            hymn_found = False
            hymn_lines = []
            current_stanza = []
            for line in f:
                stripped_line = line.strip()
                if stripped_line == f'HYMN {hymn_number}':
                    hymn_found = True
                    hymn_lines.append(f'HYMN {hymn_number}')
                elif hymn_found and stripped_line.startswith('HYMN'):
                    break
                elif hymn_found:
                    if stripped_line and stripped_line[0].isdigit() and stripped_line[1] == ' ':
                        if current_stanza:
                            hymn_lines.append(' '.join(current_stanza).strip())
                            current_stanza = [stripped_line]
                        else:
                            current_stanza.append(stripped_line)
                    else:
                        current_stanza.append(stripped_line)
            if current_stanza:
                hymn_lines.append(' '.join(current_stanza).strip())

            if hymn_lines:
                formatted_hymn = '\n\n'.join([f'<p>{line}</p>' for line in hymn_lines])
                return formatted_hymn
            else:
                return None
    except UnicodeDecodeError as e:
        print(f"Error reading the file: {e}")
        return None


# def fetch_hymn_from_file_presby(hymn_number):
#     file_path = "/home/kofi532/asedachorale/adom/templates/presby.txt"  # Adjust this path as per your file location
#     with open(file_path, 'r') as f:
#         hymn_found = False
#         hymn_lines = []
#         current_stanza = []
#         for line in f:
#             stripped_line = line.strip()
#             if stripped_line == f'HYMN {hymn_number}':
#                 hymn_found = True
#                 hymn_lines.append(f'HYMN {hymn_number}')
#             elif hymn_found and stripped_line.startswith('HYMN'):
#                 break
#             elif hymn_found:
#                 if stripped_line and stripped_line[0].isdigit() and stripped_line[1] == ' ':
#                     if current_stanza:
#                         hymn_lines.append(' '.join(current_stanza).strip())
#                         current_stanza = [stripped_line]
#                     else:
#                         current_stanza.append(stripped_line)
#                 else:
#                     current_stanza.append(stripped_line)
#         if current_stanza:
#             hymn_lines.append(' '.join(current_stanza).strip())

#         if hymn_lines:
#             formatted_hymn = '\n\n'.join([f'<p>{line}</p>' for line in hymn_lines])
#             return formatted_hymn
#         else:
#             return None
def display_hymn_anthem_(request):
    selected_hymn = request.GET.get('varrick_armah')
    def extract_html_file_names(directory):
        # List all files ending with .html
        html_files = [file for file in os.listdir(directory) if file.endswith('.html')]

        # Extract base names without extension
        base_names = [re.match(r'(.+?)\.html', file).group(1) for file in html_files]

        # Sort using a custom key
        def custom_sort_key(name):
            # Split into parts: numbers and non-numbers
            parts = re.split(r'(\d+)', name)
            # Convert numeric parts to integers for correct sorting
            parts = [int(part) if part.isdigit() else part for part in parts]
            return parts

        sorted_base_names = sorted(base_names, key=custom_sort_key)
        return sorted_base_names

    # Example usage:
    directory_path = '/home/kofi532/asedachorale/adom/templates/anthems_lyrics' # Replace with your directory path
    html_files_list = extract_html_file_names(directory_path)
    hymn_numbers = html_files_list  # Define the list of hymn numbers
    hymn_number = request.GET.get('hymn_number')


#
    if hymn_number:
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/tunes_anthems/{hymn_number}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)
        hymn_data = fetch_hymn_from_file_anthem(hymn_number)
#


#
        if hymn_data:
            hymn_data = re.sub(r'(?<!HYMN\s)(\d+)(?=\s)', r'<br><br> \1', hymn_data)
            aa = type(hymn_data)
            # lol
            return render(request, 'varrick.html', {'hymn_data': hymn_data, 'hymn_numbers': hymn_numbers})
        else:
            return render(request, 'varrick.html', {'error_message': 'Hymn not found.', 'hymn_numbers': hymn_numbers})
    else:
        return render(request, 'varrick.html', {'error_message': 'Please select or type song title.', 'hymn_numbers': hymn_numbers})


def fetch_hymn_from_file_anthem_(hymn_number):
    file_path = "/home/kofi532/asedachorale/adom/templates/armah.txt"  # Adjust this path as per your file location
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            hymn_found = False
            hymn_lines = []
            current_stanza = []
            for line in f:
                stripped_line = line.strip()
                # Check for the hymn number
                if stripped_line == hymn_number:
                    hymn_found = True
                    hymn_lines.append(hymn_number)
                elif hymn_found and stripped_line == '':
                    # Stop collecting lines if an empty line is encountered after finding the hymn
                    break
                elif hymn_found:
                    # Continue collecting lines for the current hymn
                    current_stanza.append(stripped_line)

            # Append the last stanza collected
            if current_stanza:
                hymn_lines.append(' '.join(current_stanza).strip())

            # Check if hymn lines were collected and format them
            if hymn_lines:
                formatted_hymn = '\n\n'.join([f'<p>{line}</p>' for line in hymn_lines])
                return formatted_hymn
            else:
                return None
    except UnicodeDecodeError as e:
        print(f"Error reading the file: {e}")
        return None



def display_hymn_anthem(request):
    selected_composer = request.GET.get('composer')
    hymn_number = request.GET.get('hymn_number')
    hymn_numbers = []
    hymn_data = None
    error_message = None

    if selected_composer:
        hymn_numbers = extract_html_file_names('/home/kofi532/asedachorale/adom/templates/anthems_lyrics')

    if hymn_number:
        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        request.session['random_word'] = random_word
        path = f"/home/kofi532/asedachorale/adom/templates/tunes_anthems/{hymn_number}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)
        hymn_data = fetch_hymn_from_file_anthem(hymn_number)
        if hymn_data:
            hymn_data = re.sub(r'(?<!HYMN\s)(\d+)(?=\s)', r'<br><br> \1', hymn_data)
        else:
            error_message = 'Hymn not found.'

    return render(request, 'varrick.html', {
        'hymn_data': hymn_data,
        'hymn_numbers': hymn_numbers,
        'selected_composer': selected_composer,
        'error_message': error_message,
        'hymn_number': hymn_number
    })

def extract_html_file_names(directory):
    html_files = [file for file in os.listdir(directory) if file.endswith('.html')]
    base_names = [re.match(r'(.+?)\.html', file).group(1) for file in html_files]

    def custom_sort_key(name):
        parts = re.split(r'(\d+)', name)
        parts = [int(part) if part.isdigit() else part for part in parts]
        return parts

    sorted_base_names = sorted(base_names, key=custom_sort_key)
    return sorted_base_names

def generate_random_word():
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(4))

def fetch_hymn_from_file_anthem(hymn_number):
    file_path = "/home/kofi532/asedachorale/adom/templates/armah.txt"
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            hymn_found = False
            hymn_lines = []
            current_stanza = []
            for line in f:
                stripped_line = line.strip()
                if stripped_line == hymn_number:
                    hymn_found = True
                    hymn_lines.append(hymn_number)
                elif hymn_found and stripped_line == '':
                    break
                elif hymn_found:
                    current_stanza.append(stripped_line)

            if current_stanza:
                hymn_lines.append(' '.join(current_stanza).strip())

            if hymn_lines:
                formatted_hymn = '\n\n'.join([f'<p>{line}</p>' for line in hymn_lines])
                return formatted_hymn
            else:
                return None
    except UnicodeDecodeError as e:
        print(f"Error reading the file: {e}")
        return None


# Example usage (you can comment this out or adjust as needed)
# result = fetch_hymn_from_file_presby(101)
# if result:
#     print(result)
# else:
#     print("Hymn not found or could not read the file.")




@csrf_exempt  # Only for demonstration purposes, not recommended for production
def handle_click_(request):
    lists = list(range(1, 1001))
    directory = r"adom\templates\lyrics"
    kpo = []

    with os.scandir(directory) as entries:
        for entry in entries:
            if entry.is_file():
                kpo.append(entry.name)
    file_list = kpo

    # Remove '.html' from each element in the list
    file_list = [file_name.replace('.html', '') for file_name in file_list]
    def rearrange_list(input_list):
        def extract_integer(s):
            # Extracts the integer part from the string
            num = ''
            for char in s:
                if char.isdigit():
                    num += char
                else:
                    break
            return int(num) if num else None

        # Custom sorting function based on extracted integers
        def sort_key(elem):
            return extract_integer(elem)

        # Sort the list based on extracted integers
        sorted_list = sorted(input_list, key=sort_key)
        return sorted_list

    # Example list
    original_list = file_list

    # Rearrange the list
    rearranged_list = rearrange_list(original_list)
    lists = rearranged_list
    with os.scandir(directory) as entries:
        for entry in entries:
            if entry.is_file():
                kpo.append(entry.name)

    value_to_retrieve = request.GET.get('value_to_pass', None)
    print('hard')
    print(value_to_retrieve)
    if value_to_retrieve is not None:
        clicked_value = value_to_retrieve
        request.session['clicked_value'] = clicked_value
        # return JsonResponse({'status': 'success'})
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/tunes/{clicked_value}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)
        return render(request, 'lyrics/'+str(clicked_value)+'.html', {'lists': lists, 'clicked_value':clicked_value})

    if request.method == 'POST':
        clicked_value = request.POST.get('num')
        request.session['clicked_value'] = clicked_value
        print(clicked_value)  # For demonstration, you can use this value as needed


        # return JsonResponse({'status': 'success'})
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        try:
            # path = f"/home/kofi532/asedachorale/adom/templates/tunes/{clicked_value}.xml"

            score = music21.converter.parse(path)
            score.write('midi', fp=midi_file_path)
        except:
            return render(request, 'sorry.html', {'lists': lists})
        return render(request, 'lyrics/'+str(clicked_value)+'.html', {'lists': lists, 'clicked_value':clicked_value, 'midi_messages':midi_messages})
        # return render(request, 'lyricshtml', {'lists': lists})
        # return redirect('landing_page', value_one=first_value)
    return render(request, 'base.html', {'lists': lists})

    # return redirect('landing_page') + f'?value_one={first_value}'

def search_hymn_presby (request):
    if request.method == 'POST':
        text_input_value = request.POST.get('text_input', '')
        # Process the text_input_value as needed
        print(text_input_value)


        directory_path = r"adom\templates\lyrics_presby"

        # Initialize an empty list to store file names
        kpo = []

        # Check if the directory exists
        if os.path.exists(directory_path) and os.path.isdir(directory_path):
            # Iterate through the files in the directory
            for filename in os.listdir(directory_path):
                # Append the file name to the 'kpo' list
                kpo.append(filename)

        carry = kpo.copy()
        # List all files in the directory
        file_list = os.listdir(directory_path)
        hymn_list = []
        # Loop through each file
        for file_name in file_list:
            # Check if the file is an HTML file
            if file_name.endswith(".html"):
                file_path = os.path.join(directory_path, file_name)
                with open(file_path, 'r', encoding='utf-8') as file:
                    # Read all lines into a list
                    lines = file.readlines()


                    # Print the content of line 6 (index 5 since Python uses zero-based indexing)
                    # if len(lines) >= 6:
                    if len(lines) >= 1:
                        with open(file_path, 'r', encoding='utf-8') as file:
                            html_content = file.read()
                            html_content = html_content[125:]
                            # print(html_content)
                        # print(lines[5])
                            # Remove '<br>', '<p>', and '</p>' from the string
                            cleaned_string = html_content.replace('<br/>', '').replace('<p>', '').replace('</p>', '').replace('<br>', '')
                            hymn_list.append(cleaned_string)

                        # print(cleaned_string)
                    else:
                        hymn_list.append(None)
                        # print("The file does not have at least 6 lines.")
        cut_hymn = []
        for item in hymn_list:
            # Split the string into words
            if item == None:
                cut_hymn.append(None)
            if len(str(item)) < 10:
                cut_hymn.append(None)

            if len(str(item))> 10:
                words = item.split()

                first_10_words = ' '.join(words[:70])
                cut_hymn.append(first_10_words)
        b = cut_hymn

        target_string = text_input_value

        # Calculate fuzz ratios for all items in the list
        ratios = [fuzz.ratio(item, target_string) for item in b]

        # Find the top 5 indexes with the highest fuzz ratios
        top_5_indexes = sorted(range(len(ratios)), key=lambda i: ratios[i], reverse=True)[:10]
        result = [carry[i] for i in top_5_indexes]
        result = [filename.replace('.html', '') for filename in result]

        hymning = [cut_hymn[i] for i in top_5_indexes]
        mylist = zip(result, hymning)
        context = {
            'mylist': mylist,
        }
        return render(request, 'search_presby.html',context)
        # return HttpResponse(f'Text submitted: {result}')
    result = []
    hymning = []
    mylist = zip(result, hymning)
    context = {
        'mylist': mylist,
    }
    return render(request, 'search_presby.html',context)

def search_hymn_ang (request):
    if request.method == 'POST':
        text_input_value = request.POST.get('text_input', '')
        # Process the text_input_value as needed
        print(text_input_value)


        directory_path = r"adom\templates\lyrics_ang"

        # Initialize an empty list to store file names
        kpo = []

        # Check if the directory exists
        if os.path.exists(directory_path) and os.path.isdir(directory_path):
            # Iterate through the files in the directory
            for filename in os.listdir(directory_path):
                # Append the file name to the 'kpo' list
                kpo.append(filename)

        carry = kpo.copy()
        # List all files in the directory
        file_list = os.listdir(directory_path)
        hymn_list = []
        # Loop through each file
        for file_name in file_list:
            # Check if the file is an HTML file
            if file_name.endswith(".html"):
                file_path = os.path.join(directory_path, file_name)
                with open(file_path, 'r', encoding='utf-8') as file:
                    # Read all lines into a list
                    lines = file.readlines()


                    # Print the content of line 6 (index 5 since Python uses zero-based indexing)
                    if len(lines) >= 6:

                        # print(lines[5])
                        # Remove '<br>', '<p>', and '</p>' from the string
                        cleaned_string = lines[5].replace('<br/>', '').replace('<p>', '').replace('</p>', '').replace('<br>', '')
                        hymn_list.append(cleaned_string)

                        # print(cleaned_string)
                    else:
                        hymn_list.append(None)
                        print("The file does not have at least 6 lines.")
        cut_hymn = []
        for item in hymn_list:
            # Split the string into words
            if item == None:
                cut_hymn.append(None)
            if len(str(item)) < 10:
                cut_hymn.append(None)

            if len(str(item))> 10:
                words = item.split()

                first_10_words = ' '.join(words[:20])
                cut_hymn.append(first_10_words)
        b = cut_hymn

        target_string = text_input_value

        # Calculate fuzz ratios for all items in the list
        ratios = [fuzz.ratio(item, target_string) for item in b]

        # Find the top 5 indexes with the highest fuzz ratios
        top_5_indexes = sorted(range(len(ratios)), key=lambda i: ratios[i], reverse=True)[:10]
        result = [carry[i] for i in top_5_indexes]
        result = [filename.replace('.html', '') for filename in result]

        hymning = [cut_hymn[i] for i in top_5_indexes]
        mylist = zip(result, hymning)
        context = {
            'mylist': mylist,
        }
        return render(request, 'search_ang.html',context)
        # return HttpResponse(f'Text submitted: {result}')
    result = []
    hymning = []
    mylist = zip(result, hymning)
    context = {
        'mylist': mylist,
    }
    return render(request, 'search_ang.html',context)



def search_hymn(request):
    if request.method == 'POST':
        text_input_value = request.POST.get('text_input', '')
        # Process the text_input_value as needed
        print(text_input_value)


        directory_path = r"adom\templates\lyrics"

        # Initialize an empty list to store file names
        kpo = []

        # Check if the directory exists
        if os.path.exists(directory_path) and os.path.isdir(directory_path):
            # Iterate through the files in the directory
            for filename in os.listdir(directory_path):
                # Append the file name to the 'kpo' list
                kpo.append(filename)

        carry = kpo.copy()
        # List all files in the directory
        file_list = os.listdir(directory_path)
        hymn_list = []
        # Loop through each file
        for file_name in file_list:
            # Check if the file is an HTML file
            if file_name.endswith(".html"):
                file_path = os.path.join(directory_path, file_name)
                with open(file_path, 'r', encoding='utf-8') as file:
                    # Read all lines into a list
                    lines = file.readlines()


                    # Print the content of line 6 (index 5 since Python uses zero-based indexing)
                    if len(lines) >= 6:

                        # print(lines[5])
                        # Remove '<br>', '<p>', and '</p>' from the string
                        cleaned_string = lines[5].replace('<br/>', '').replace('<p>', '').replace('</p>', '').replace('<br>', '')
                        hymn_list.append(cleaned_string)

                        # print(cleaned_string)
                    else:
                        hymn_list.append(None)
        cut_hymn = []
        for item in hymn_list:
            # Split the string into words
            if item == None:
                cut_hymn.append(None)
            if len(str(item)) < 10:
                cut_hymn.append(None)

            if len(str(item))> 10:
                words = item.split()

                first_10_words = ' '.join(words[:20])
                cut_hymn.append(first_10_words)
        b = cut_hymn

        target_string = text_input_value

        # Calculate fuzz ratios for all items in the list
        ratios = [fuzz.ratio(item, target_string) for item in b]

        # Find the top 5 indexes with the highest fuzz ratios
        top_5_indexes = sorted(range(len(ratios)), key=lambda i: ratios[i], reverse=True)[:10]
        result = [carry[i] for i in top_5_indexes]
        result = [filename.replace('.html', '') for filename in result]

        hymning = [cut_hymn[i] for i in top_5_indexes]
        mylist = zip(result, hymning)
        context = {
            'mylist': mylist,
        }
        return render(request, 'search.html',context)
        # return HttpResponse(f'Text submitted: {result}')
    result = []
    hymning = []
    mylist = zip(result, hymning)
    context = {
        'mylist': mylist,
    }
    return render(request, 'search.html',context)


def previous_view(request):

    first_value = "example_value"  # Replace this with your logic to get the actual value

    # Redirect to the landing page while passing the first value in the URL
    return redirect('music_view', value_one=first_value)




def one(request):
    onee= 'onee'
    return render(request, 'base.html', {'onee': onee})

def two(request):
    return render(request, 'index.html', {})




# views.py

def first(request):

    return render(request, 'index.html', {})

from django.conf import settings

def download_midi(request):
    random_word = request.session.get('random_word', None)

    midi_file_path = os.path.join(settings.MEDIA_ROOT, random_word+'.mid')
    response = FileResponse(open(midi_file_path, 'rb'))
    response['Content-Disposition'] = f'attachment; filename="{random_word}.mid"'
    return response



from pydub import AudioSegment
import os


def download_midi_final(request):
    hymn_number = request.session.get('hymn_number', None)
    random_word = request.session.get('random_letters', None)

    request.session['random_word'] = random_word


    # Directory containing the audio files
    directory = r"/home/kofi532/asedachorale/media/inn"

    target_code2 = random_word
    target_hymnnumber = hymn_number


    print('bbbbtt')
    print(target_code2)
    print(target_hymnnumber)
    # List to store matching file paths
    matching_files = []

    # Iterate over all files in the directory
    for filename in os.listdir(directory):
        if filename.endswith(".mid"):
            # Split the filename into parts based on underscores
            parts = filename.split('_')

            # Check if the file matches the desired code2 and hymnnumber
            if len(parts) == 3 and parts[1] == target_code2 and parts[2].startswith(target_hymnnumber):
                # Add the full file path to the list
                matching_files.append(os.path.join(directory, filename))

    # Print the list of matching files
    print("Matching files:")
    for file in matching_files:
        print(file)

    people_num = len(matching_files)
    request.session['people_num'] = int(people_num)
    # List of file paths to the audio files you want to merge
    audio_files = matching_files



    # Load the first audio file
    combined = AudioSegment.from_file(audio_files[0])

    # Overlay (merge) the remaining audio files
    for file in audio_files[1:]:
        audio = AudioSegment.from_file(file)
        combined = combined.overlay(audio)

    # Specify the full path where you want to save the file
    output_path = f"/home/kofi532/asedachorale/media/inn/final_{target_code2}_{target_hymnnumber}.mp3"
    combined.export(output_path, format="mp3")



    # Construct the filename with the new format
    # midi_filename = f'final_{random_word}_{hymn_number}.mid'
    midi_filename = f"final_{target_code2}_{target_hymnnumber}.mp3"

    print(midi_filename)
    # Construct the full path to the MIDI file in the 'inn' directory
    midi_file_path = os.path.join(settings.MEDIA_ROOT, 'inn', midi_filename)

    # Return the file response
    response = FileResponse(open(midi_file_path, 'rb'))
    response['Content-Disposition'] = f'attachment; filename="{midi_filename}"'
    return response



def final_audio(request):
    hymn_numberr = request.session.get('hymn_number', None)
    random_wordd = request.session.get('random_letters', None)
    people_num = request.session.get('people_num', None)
    if people_num is not None:
        people_num = int(people_num)-1
    return render(request, 'final_audio.html', {'people_num':people_num, 'hymn_numberr':hymn_numberr, 'random_wordd':random_wordd})


def contact(request):
    return render(request, 'contact.html')

def privacy(request):
    return render(request, 'privacy.html')

def anthems(request):
    return render(request, 'search_anthems.html')

def armah(request):
    directory = r'/home/kofi532/asedachorale/adom/templates/anthems_lyrics'
    file_names = [filename[:-5] for filename in os.listdir(directory) if filename.endswith('.html')]
    if request.method == 'POST':
        clicked_value = request.POST.get('num')  # Extract the value of the clicked button
        # return JsonResponse({'status': 'success'})
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/tunes_anthems/{clicked_value}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)
        # return render(request, 'lyrics/'+str(clicked_value)+'.html', {'lists': lists, 'clicked_value':clicked_value})
        clicked_value=clicked_value.upper()
        return render(request, 'anthems_lyrics/'+str(clicked_value)+'.html', {'clicked_value':clicked_value})

    return render(request, 'armah.html', {'file_names': file_names})


def armah_songs(request):
    # clicked_value = ''
    # request.session['clicked_value'] = clicked_value
    clicked_value = request.session.get('clicked_value', None)
    return render(request, 'anthems_lyrics/'+str(clicked_value)+'.html', {'clicked_value':clicked_value})



def display_pdf(request):
    pdf_path = "C:/Users/KOFI ADUKPO/Downloads/1557429_February_2024_payslip.pdf"  # Replace 'path_to_your_pdf.pdf' with the actual path to your PDF file
    if os.path.exists(pdf_path):
        with open(pdf_path, 'rb') as f:
            pdf_data = f.read()
            encoded_pdf = base64.b64encode(pdf_data).decode('utf-8')
        return render(request, 'music_player.html', {'encoded_pdf': encoded_pdf})
    else:
        return render(request, 'sorry.html')

# hymns/views.py

from django.shortcuts import render
from .forms import HymnSearchForm

HYMN_FILES = {
    'A & M': 'C:/Users/KOFI ADUKPO/Desktop/code/asedachorale_/adom/templates/ang.txt',
    'M.H.B': 'C:/Users/KOFI ADUKPO/Desktop/code/asedachorale_/adom/templates/mbh.txt',
    'P.H.B': 'C:/Users/KOFI ADUKPO/Desktop/code/asedachorale_/adom/templates/presby.txt',
}


def search_hymns(query):
    results = []
    query_lower = query.lower()

    for source, filepath in HYMN_FILES.items():
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            hymns = content.split('HYMN ')

            for hymn in hymns:
                if query_lower in hymn.lower():
                    hymn_number = 'HYMN ' + hymn.split('\n')[0].strip()
                    hymn_content = '\n'.join(hymn.split('\n')[1:]).strip()
                    results.append((source, hymn_number, hymn_content))

    results = sorted(results, key=lambda x: x[1])[:5]
    return results

def hymn_search_view(request):
    form = HymnSearchForm()
    results = []
    if request.method == 'POST':
        form = HymnSearchForm(request.POST)
        if form.is_valid():
            query = form.cleaned_data['query']
            results = search_hymns(query)
            for i, (source, hymn_number, hymn_content) in enumerate(results):
                hymn_number_cleaned = hymn_number.split()[1]
                if source == 'M.H.B':
                    results[i] = (source, hymn_number, hymn_content, f"/mhb/?hymn_number={hymn_number_cleaned}")
                elif source == 'P.H.B':
                    results[i] = (source, hymn_number, hymn_content, f"/presby/?hymn_number={hymn_number_cleaned}")
                elif source == 'A & M':
                    results[i] = (source, hymn_number, hymn_content, f"/anglican/?hymn_number={hymn_number_cleaned}")

    return render(request, 'search.html', {'form': form, 'results': results})

def hymn_detail_view(request, source, hymn_number):
    filepath = HYMN_FILES.get(source)
    print(hymn_number, source)
    hymn_content = ''
    if filepath:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            hymns = content.split('HYMN ')
            for hymn in hymns:
                if hymn.startswith(hymn_number):
                    hymn_content = '\n'.join(hymn.split('\n')[1:]).strip()
                    break

    return render(request, 'search.html', {'source': source, 'hymn_number': hymn_number, 'hymn_content': hymn_content})


def display_notes(request):
    # You can set a default value for number_of_columns if not provided
    number_of_columns = int(request.GET.get('columns', 7))

    notes = ['d', 'r', 'm', 'f', 's', 'l', 't', 'Rest']
    durations = [0.25, 0.5, 0.75, 1, 2, 3, 4]

    voice_parts = {
        'Soprano': notes[:number_of_columns],
        'Alto': notes[:number_of_columns],
        'Tenor': notes[:number_of_columns],
        'Bass': notes[:number_of_columns],
    }

    notes_range = range(1, number_of_columns + 1)  # Generate a range based on the number of columns

    context = {
        'voice_parts': voice_parts,
        'notes_range': notes_range,
        'note_options': notes,
        'duration_options': durations,
    }
    return render(request, 'solfa.html', context)


from django.shortcuts import render

def music_notes_view(request):

    path = "/home/kofi532/asedachorale/adom/templates/tunes/271.xml"
    score = music21.converter.parse(path)

    # Initialize a list to store notes and rests at each point in time
    notes_and_rests_by_time = []
    notes_and_rests_by_time_ = []

    # Get all the notes, chords, and rests from the score
    all_notes = score.flat.getElementsByClass(music21.note.GeneralNote)

    # Create a dictionary to group elements by their starting offset
    elements_by_offset = {}

    # Iterate through the notes, chords, and rests and group them by offset
    for element in all_notes:
        offset = element.offset
        if offset not in elements_by_offset:
            elements_by_offset[offset] = []
        elements_by_offset[offset].append(element)

    # Sort the offsets in ascending order
    sorted_offsets = sorted(elements_by_offset.keys())

    notss = []

    # Iterate through the sorted offsets and collect notes and rests at each point in time
    for offset in sorted_offsets:
        elements = elements_by_offset[offset]
        notes_and_rests = []
        nots=[]

        for element in elements:
            if isinstance(element, music21.note.Note):
                pitch = element.pitch
                parts = re.split(r'(\d+)', str(pitch))
                modified_item = ''.join(parts)
                pitch = modified_item
                notes_and_rests.append(f"{pitch}") # {element.duration.quarterLength}
                nots.append(f"{pitch} {element.duration.quarterLength}")

            elif isinstance(element, music21.chord.Chord):
                for chord_note in element:
                    chord_pitch = chord_note.pitch
                    parts = re.split(r'(\d+)', str(chord_pitch))
                    modified_item = ''.join(parts)
                    chord_pitch = modified_item
                    notes_and_rests.append(f"{chord_pitch}") # {chord_note.duration.quarterLength}
                    nots.append(f"{chord_pitch} {chord_note.duration.quarterLength}")

            elif isinstance(element, music21.note.Rest):
                pass
                # notes_and_rests.append(f"Rest Duration: {element.duration.quarterLength}")

        notes_and_rests_by_time.append(notes_and_rests)
        notes_and_rests_by_time_.append(nots)
        notes = notes_and_rests_by_time_
    for sublist in notes:
        if len(sublist) < 4:
            print("A sublist has fewer than 4 items:", sublist)
            # Create DataFrame
            df = pd.DataFrame(notes, columns=['Note1', 'Note2', 'Note3', 'Note4'])

            # Function to extract duration from note string
            def extract_duration(note):
                if isinstance(note, str):
                    parts = note.split()
                    if len(parts) == 2 and parts[1].replace('.', '').isdigit():
                        return float(parts[1])
                return 0.0

            # Add cumulative duration columns
            for col in df.columns:
                df[col + '_Cumulative'] = df[col].apply(extract_duration).cumsum()

            # Display the updated DataFrame
            print(df)
            # Get the index of the first sublist with less than 4 members
            index = next((i for i, sublist in enumerate(notes) if len(sublist) < 4), None)
            index = index -1
            print("Index of the first sublist with less than 4 members:", index)
            # Function to check the next sublist after the given index
            def check_next_sublist_length(notes, index):
                if index + 1 < len(notes):
                    next_sublist = notes[index + 1]
                    return len(next_sublist) < 4
                return False

            # Check the next sublist
            has_less_than_4_items = check_next_sublist_length(notes, index)
            print(f"The next sublist after index {index} has less than 4 items: {has_less_than_4_items}")
            # Retrieve the highest cumulative duration and corresponding column names
            def get_highest_cumulative_info(df, index):
                if index >= 0:
                    # Get the cumulative duration values for the specified row
                    cumulative_values = df.iloc[index, df.columns.str.endswith('_Cumulative')]
                    # Find the maximum value
                    max_duration = cumulative_values.max()
                    # Get the column names with the maximum value
                    columns_with_max_duration = cumulative_values[cumulative_values == max_duration].index.tolist()
                    return max_duration, columns_with_max_duration
                return None, []

            # Execute the function
            max_duration, columns_with_max_duration = get_highest_cumulative_info(df, index)

            print(f"Highest cumulative duration at index {index}: {max_duration}")
            print("Column names with this highest cumulative duration:", columns_with_max_duration)
            # Define the lists
            list1 = ['Note1_Cumulative', 'Note2_Cumulative', 'Note3_Cumulative', 'Note4_Cumulative']
            list2 = columns_with_max_duration

            # Retrieve members in list1 that are not in list2
            result = [item for item in list1 if item not in list2]

            print(result)  # Output: ['Note2_Cumulative']

            def replace_cumulative_notes(lst):
                replacements = {
                    'Note1_Cumulative': 0,
                    'Note2_Cumulative': 1,
                    'Note3_Cumulative': 2,
                    'Note4_Cumulative': 3
                }

                return [replacements.get(item, item) for item in lst]

            # Example usage
            input_list = ['Note1_Cumulative', 'Note2_Cumulative', 'Other', 'Note3_Cumulative', 'Note4_Cumulative']
            input_list = result
            output_list = replace_cumulative_notes(input_list)
            print(output_list)
            original_list =notes[index + 1]
            desired_length = 4

            # Create a new list with '-' as placeholders
            modified_list = ['-'] * desired_length

            # Insert the original list elements at their respective indexes
            indices = output_list

            # Ensure the indices length matches the original_list length
            for i, item in enumerate(original_list):
                if i < len(indices):
                    modified_list[indices[i]] = item

            print(modified_list)

            # New value to replace notes[6]
            new_value = modified_list
            # Replace the element at index 6
            notes[index+1] = new_value

            # Print the updated list
            print('kofi')
            print(notes)
            aaa = notes.copy()
    def note_to_solfa(note, key):
        solfa_mappings = {
            'G major': {
                'F': 'r', 'B-': 's', 'D': 'ta', 'G': 'm', 'E-': 'd',
                'C': 'l', 'A': 'f', 'F#': 'r', 'B': 's', 'D#': 't',
                'C#': 'l', 'E': 'd', 'G#': 'm', 'A#': 'fe', 'A-': 'f'
            },
            'E- major': {
                'F': 'r', 'B-': 's', 'D': 'ta', 'G': 'm', 'E-': 'd',
                'C': 'l', 'A': 'f', 'F#': 'r', 'B': 's', 'D#': 't',
                'C#': 'l', 'E': 'd', 'G#': 'm','A#': 'fe', 'A-': 'f'
            }
        }

        mapping = solfa_mappings[key]
        if note == '-':
            return '-'
        note_name, duration = note.split()
        note_name = note_name[:-1]  # Remove the octave number
        solfa = mapping.get(note_name, note_name)
        return f"{solfa} {duration}"

    notes_ = notes

    solfa_notes = [[note_to_solfa(note, key='E- major') for note in chord] for chord in notes_]
    chords = []
    for chord in solfa_notes:
        chords.append(chord)
        print(chord)


                        # def note_to_solfa(note):
            #     solfa_mapping = {
            #         'F': 'r', 'B-': 's', 'D': 'ta', 'G': 'm', 'E-': 'd',
            #         'C': 'l', 'A': 'f', 'F#': 'r', 'B': 's', 'D#': 't',
            #         'C#': 'l', 'E': 'd', 'G#': 'm','A#': 'fe', 'A-': 'f'
            #     }
            #     note_name, duration = note.split()
            #     note_name = note_name[:-1]  # Remove the octave number
            #     solfa = solfa_mapping.get(note_name, note_name)
            #     return f"{solfa} {duration}"

            # notes_ = notes

            # solfa_notes = [[note_to_solfa(note) for note in chord if note != '-'] for chord in notes_]
            # chords = []
            # for chord in solfa_notes:
            #     chords.append(chord)
            # notes = chords
    return render(request, 'jot_.html', {'data': chords})


from django.shortcuts import render, redirect
from .models import AudioRecording

def upload_audioo(request):
    if request.method == 'POST':
        audio_data = request.POST.get('audio_data')
        username = request.user.username  # Get the logged-in username

        # Save the audio recording with the username
        AudioRecording.objects.create(audio_data=audio_data, username=username)
        return redirect('display_hymn')  # Replace with your success URL

    return render(request, 'hymn_display.html')


import base64
import os
from django.conf import settings
from django.core.files.base import ContentFile
from django.http import HttpResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime



@csrf_exempt
def upload_audioo(request):
    if request.method == 'POST':

        # Get the current date and time
        current_datetime = datetime.now()

        # Format the date and time as a string
        formatted_datetime = current_datetime.strftime("%Y-%m-%d %H:%M:%S")
        formatted_datetime = formatted_datetime.replace(" ", "^")
        username = request.user.username
        number_ofhymn = request.session.get('number_ofhymn', None)
        print(f"this is it {number_ofhymn} ")
        audio_data = request.POST.get('audio_data')
        format, audio_str = audio_data.split(';base64,')
        ext = format.split('/')[-1]
        audio_file = ContentFile(base64.b64decode(audio_str), name=f'recording.{ext}')

        # Ensure the 'inn' directory exists
        inn_directory = os.path.join(settings.MEDIA_ROOT, 'inn')
        os.makedirs(inn_directory, exist_ok=True)
        random_letters = ''.join(random.choices(string.ascii_letters + string.digits, k=4))
        # Save the file to the 'inn' directory
        file_path = os.path.join(inn_directory, f'{str(username)}_{str(random_letters)}_{str(number_ofhymn)}.mid')
        with open(file_path, 'wb') as f:
            f.write(audio_file.read())

        return HttpResponse('Audio uploaded successfully')
    return HttpResponse('Invalid request method', status=405)


from django.shortcuts import render
from django.http import HttpResponse
from django.core.files.base import ContentFile
from django.conf import settings
from .models import AudioRecord
import os
import base64
import random
import string
from datetime import datetime

def upload_audioo(request):
    if request.method == 'POST':
        # Get the current date and time
        current_datetime = datetime.now()

        # Format the date and time as a string
        formatted_datetime = current_datetime.strftime("%Y-%m-%d %H:%M:%S")
        formatted_datetime = formatted_datetime.replace(" ", "^")
        username = request.user.username
        number_ofhymn = request.session.get('number_ofhymn', None)
        print(f"this is it {number_ofhymn} ")
        audio_data = request.POST.get('audio_data')
        format, audio_str = audio_data.split(';base64,')
        ext = format.split('/')[-1]
        audio_file = ContentFile(base64.b64decode(audio_str), name=f'recording.{ext}')

        # Ensure the 'inn' directory exists
        inn_directory = os.path.join(settings.MEDIA_ROOT, 'inn')
        os.makedirs(inn_directory, exist_ok=True)
        random_letters = ''.join(random.choices(string.ascii_letters + string.digits, k=4))
        # Save the file to the 'inn' directory
        file_path = os.path.join(inn_directory, f'{str(username)}_{str(random_letters)}_{str(number_ofhymn)}.mid')
        with open(file_path, 'wb') as f:
            f.write(audio_file.read())

        # Save details to the database
        AudioRecord.objects.create(
            user=request.user,
            upload_datetime=current_datetime,
            # file_path=file_path,
            hymn_number=number_ofhymn,
            random_letters=random_letters
        )

        return HttpResponse('Audio uploaded successfully')
    return HttpResponse('Invalid request method', status=405)


from django.shortcuts import render, redirect
from django.http import HttpResponse
from datetime import datetime
import os, random, string
from django.core.files.base import ContentFile
from .models import AudioRecord
from django.conf import settings

def upload_audio(request):
    if request.method == 'POST':
        # Get the current date and time
        current_datetime = datetime.now()

        # Format the date and time as a string
        formatted_datetime = current_datetime.strftime("%Y-%m-%d %H:%M:%S")
        formatted_datetime = formatted_datetime.replace(" ", "^")
        username = request.user.username
        number_ofhymn = request.session.get('number_ofhymn', None)
        print(f"this is it {number_ofhymn} ")
        audio_data = request.POST.get('audio_data')
        format, audio_str = audio_data.split(';base64,')
        ext = format.split('/')[-1]
        audio_file = ContentFile(base64.b64decode(audio_str), name=f'recording.{ext}')

        # Ensure the 'inn' directory exists
        inn_directory = os.path.join(settings.MEDIA_ROOT, 'inn')
        os.makedirs(inn_directory, exist_ok=True)
        # random_letters = request.POST.get('recording_code')
        random_letters = request.session.get('random_letters', None)
        if random_letters == None:
            random_letters = request.session.get('random_word', None)
        print(f'I am fine {random_letters}')
        joining = request.session.get('joining', None)
        # if joining == 'true':
        if username:
            print(f'I am fine {username}')
            if random_letters is not None:
                random_letters = ''.join(random.choices(string.ascii_letters + string.digits, k=4))

                # Save the file to the 'inn' directory
                file_path = os.path.join(inn_directory, f'{str(username)}_{str(random_letters)}_{str(number_ofhymn)}.mid')
                with open(file_path, 'wb') as f:
                    f.write(audio_file.read())
                # Redirect back to the same hymn with random_letters in the session
                request.session['random_letters'] = random_letters
                tempo_num = request.session.get('tempo_num', None)
                # Save details to the database
                AudioRecord.objects.create(
                    user=request.user,
                    upload_datetime=current_datetime,
                    hymn_number=number_ofhymn,
                    random_letters=random_letters,
                    tempo = tempo_num
                )
                print('seee')
                print(request.user)
                print(current_datetime)
                print(number_ofhymn)
                print(random_letters)
                print(tempo_num)
                return HttpResponse('Successfully submitted. <a href="/">Home</a>')

            else:
                # Save the file to the 'inn' directory
                print(f'the level is {random_letters}')
                random_code = ''.join(random.choices(string.ascii_letters + string.digits, k=4))
                file_path = os.path.join(inn_directory, f'{str(random_code)}_{str(random_letters)}_{str(number_ofhymn)}.mid')
                with open(file_path, 'wb') as f:
                    f.write(audio_file.read())
                return HttpResponse('Successfully submitted. <a href="/">Home</a>')


                # Redirect back to the same hymn with random_letters in the session
                request.session['random_letters'] = random_letters
                # tempo_num = request.session.get('tempo_num', None)
                # # Save details to the database
                # AudioRecord.objects.create(
                #     user=request.user,
                #     upload_datetime=current_datetime,
                #     hymn_number=number_ofhymn,
                #     random_letters=random_letters,
                #     tempo = tempo_num
                # )

            return redirect('display_hymn')  # Assuming this is the hymn page URL pattern

        else:

            if random_letters == None:
                random_letters = ''.join(random.choices(string.ascii_letters + string.digits, k=4))

                # Save the file to the 'inn' directory
                file_path = os.path.join(inn_directory, f'{str(username)}_{str(random_letters)}_{str(number_ofhymn)}.mid')
                with open(file_path, 'wb') as f:
                    f.write(audio_file.read())
                return HttpResponse('Successfully submitted. <a href="/">Home</a>')
            else:
                random_letterd = ''.join(random.choices(string.ascii_letters + string.digits, k=4))
                # Save the file to the 'inn' directory
                file_path = os.path.join(inn_directory, f'{str(random_letterd)}_{str(random_letters)}_{str(number_ofhymn)}.mid')
                with open(file_path, 'wb') as f:
                    f.write(audio_file.read())
                return HttpResponse('Successfully submitted. <a href="/">Home</a>')
        # tempo_num = request.session.get('tempo_num', None)
        # # Save details to the database
        # AudioRecord.objects.create(
        #     user=request.user,
        #     upload_datetime=current_datetime,
        #     hymn_number=number_ofhymn,
        #     random_letters=random_letters,
        #     tempo = tempo_num
        # )
        # Redirect back to the same hymn with random_letters in the session
        request.session['random_letters'] = random_letters
        return redirect('display_hymn')  # Assuming this is the hymn page URL pattern

    return HttpResponse('Invalid request method', status=405)





def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('hymn_search')  # Replace 'home' with your home view name
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


from django.shortcuts import render, redirect
from .models import AudioRecord  # Import your model

def join_group_recording(request):
    if request.method == "POST":
        recording_code = request.POST.get('recording_code')
        request.session['recording_code'] = recording_code
        print(f'___join_group_recording {recording_code}')
        number_ofhymn = request.session.get('number_ofhymn', None)
        recording_code = recording_code.replace(' ', '')

        if recording_code and number_ofhymn:
            # Query the database for a matching record
            try:
                record = AudioRecord.objects.get(random_letters=recording_code, hymn_number=number_ofhymn)
                username = record.user.username  # Retrieve the username
                tempo = record.tempo
                print(number_ofhymn)
                print(f"Username: {username}")
            except AudioRecord.DoesNotExist:
                tempo = None
                print("No matching record found.")
            request.session['recording_code'] = recording_code
            request.session['number_ofhymn'] = number_ofhymn

            if tempo:
                request.session['tempo_num'] = tempo
                request.session['username'] = username

                if number_ofhymn.startswith('am'):

                    return redirect('display_hymn_ang_ang')
                else:
                    return redirect('display_hymn_meth')  # Redirect after processing
            else:
                return HttpResponse('You entered an invalid code for this hymn.')

    # return redirect('display_hymn')


def display_hymn_meth(request):
    usernamee = request.session.get('username')
    request.session['joining'] = 'true'
    recording_code = request.session.get('recording_code', None)
    # number_ofhymn = request.session.get('number_ofhymn', None)
    print(f'<<<join_group_recording {recording_code}')
    request.session['recording_code'] = recording_code
    request.session['random_letters'] = recording_code
    def extract_html_file_names(directory):
        # List all files ending with .html
        html_files = [file for file in os.listdir(directory) if file.endswith('.html')]

        # Extract base names without extension
        base_names = [re.match(r'(.+?)\.html', file).group(1) for file in html_files]

        # Sort using a custom key
        def custom_sort_key(name):
            # Split into parts: numbers and non-numbers
            parts = re.split(r'(\d+)', name)
            # Convert numeric parts to integers for correct sorting
            parts = [int(part) if part.isdigit() else part for part in parts]
            return parts

        sorted_base_names = sorted(base_names, key=custom_sort_key)
        return sorted_base_names

    # Example usage:
    directory_path = '/home/kofi532/asedachorale/adom/templates/lyrics' # Replace with your directory path
    html_files_list = extract_html_file_names(directory_path)
    hymn_numbers = html_files_list  # Define the list of hymn numbers
    number_ofhymn = request.session.get('number_ofhymn', None)
    hymn_number = str(number_ofhymn)
    hymn_number = hymn_number.replace('mhb', '')
    hymn_number = hymn_number.replace('am', '')

##
    if hymn_number is not None:
        # number_hymn = hymn_number.copy()
        print('there is the')
        print(type(hymn_number))
        print((hymn_number))
        # hymn_number = hymn_number.replace('mhb', '')
        # hymn_number = str(hymn_number)
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        request.session['number_ofhymn'] = 'mhb'+hymn_number

        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/tunes/{hymn_number}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)
        hymn_data = fetch_hymn_from_file(hymn_number)
        # Initialize a list to store notes and rests at each point in time
        notes_and_rests_by_time = []
        notes_and_rests_by_time_ = []

        # Get all the notes, chords, and rests from the score
        all_notes = score.flat.getElementsByClass(music21.note.GeneralNote)

        # Create a dictionary to group elements by their starting offset
        elements_by_offset = {}

        # Iterate through the notes, chords, and rests and group them by offset
        for element in all_notes:
            offset = element.offset
            if offset not in elements_by_offset:
                elements_by_offset[offset] = []
            elements_by_offset[offset].append(element)

        # Sort the offsets in ascending order
        sorted_offsets = sorted(elements_by_offset.keys())

        notss = []

        # Iterate through the sorted offsets and collect notes and rests at each point in time
        for offset in sorted_offsets:
            elements = elements_by_offset[offset]
            notes_and_rests = []
            nots=[]

            for element in elements:
                if isinstance(element, music21.note.Note):
                    pitch = element.pitch
                    parts = re.split(r'(\d+)', str(pitch))
                    modified_item = ''.join(parts)
                    pitch = modified_item
                    notes_and_rests.append(f"{pitch}") # {element.duration.quarterLength}
                    nots.append(f"{pitch} {element.duration.quarterLength}")

                elif isinstance(element, music21.chord.Chord):
                    for chord_note in element:
                        chord_pitch = chord_note.pitch
                        parts = re.split(r'(\d+)', str(chord_pitch))
                        modified_item = ''.join(parts)
                        chord_pitch = modified_item
                        notes_and_rests.append(f"{chord_pitch}") # {chord_note.duration.quarterLength}
                        nots.append(f"{chord_pitch} {chord_note.duration.quarterLength}")

                elif isinstance(element, music21.note.Rest):
                    pass
                    # notes_and_rests.append(f"Rest Duration: {element.duration.quarterLength}")

            notes_and_rests_by_time.append(notes_and_rests)
            notes_and_rests_by_time_.append(nots)
            notes = notes_and_rests_by_time_
#
            data = notes
            # Function to extract note and octave
            def get_note_octave(note):
                parts = note.split()
                note_part = parts[0][:-1]
                octave = int(parts[0][-1])
                return note_part, octave

            # Sort each sublist by octave and then by note alphabetically
            sorted_data = [
                sorted(sublist, key=lambda x: (get_note_octave(x)[1], get_note_octave(x)[0]), reverse=True)
                for sublist in data
            ]

            sorted_data
#
            data = sorted_data
            data = notes_and_rests_by_time_
            # Function to remove duplicates if sublist has more than 4 members
            def remove_excess_duplicates(data):
                new_data = []
                for sublist in data:
                    if len(sublist) > 4:
                        seen = set()
                        filtered = []
                        for item in sublist:
                            if item not in seen:
                                seen.add(item)
                                filtered.append(item)
                            elif len(filtered) < 4:
                                filtered.append(item)
                        new_data.append(filtered[:4])
                    else:
                        new_data.append(sublist)
                return new_data

            result = remove_excess_duplicates(data)
            # print(result)
            notes_and_rests_by_time_ = result
            notes_and_rests_by_time_ = result
        # print('fir the check')
        # print(notes_and_rests_by_time_)
        for sublist in notes:
            if len(sublist) < 4:
                # print("A sublist has fewer than 4 items:", sublist)
                # Create DataFrame
                df = pd.DataFrame(notes, columns=['Note1', 'Note2', 'Note3', 'Note4'])

                # Function to extract duration from note string
                def extract_duration(note):
                    if isinstance(note, str):
                        parts = note.split()
                        if len(parts) == 2 and parts[1].replace('.', '').isdigit():
                            return float(parts[1])
                    return 0.0

                # Add cumulative duration columns
                for col in df.columns:
                    df[col + '_Cumulative'] = df[col].apply(extract_duration).cumsum()

                # Display the updated DataFrame
                # print(df)
                # Get the index of the first sublist with less than 4 members
                index = next((i for i, sublist in enumerate(notes) if len(sublist) < 4), None)
                index = index -1
                # print("Index of the first sublist with less than 4 members:", index)
                # Function to check the next sublist after the given index
                def check_next_sublist_length(notes, index):
                    if index + 1 < len(notes):
                        next_sublist = notes[index + 1]
                        return len(next_sublist) < 4
                    return False

                # Check the next sublist
                has_less_than_4_items = check_next_sublist_length(notes, index)
                # print(f"The next sublist after index {index} has less than 4 items: {has_less_than_4_items}")
                # Retrieve the highest cumulative duration and corresponding column names
                def get_highest_cumulative_info(df, index):
                    if index >= 0:
                        # Get the cumulative duration values for the specified row
                        cumulative_values = df.iloc[index, df.columns.str.endswith('_Cumulative')]
                        # Find the maximum value
                        max_duration = cumulative_values.max()
                        # Get the column names with the maximum value
                        columns_with_max_duration = cumulative_values[cumulative_values == max_duration].index.tolist()
                        return max_duration, columns_with_max_duration
                    return None, []

                # Execute the function
                max_duration, columns_with_max_duration = get_highest_cumulative_info(df, index)

                # print(f"Highest cumulative duration at index {index}: {max_duration}")
                # print("Column names with this highest cumulative duration:", columns_with_max_duration)
                # Define the lists
                list1 = ['Note1_Cumulative', 'Note2_Cumulative', 'Note3_Cumulative', 'Note4_Cumulative']
                list2 = columns_with_max_duration

                # Retrieve members in list1 that are not in list2
                result = [item for item in list1 if item not in list2]

                # print(result)  # Output: ['Note2_Cumulative']

                def replace_cumulative_notes(lst):
                    replacements = {
                        'Note1_Cumulative': 0,
                        'Note2_Cumulative': 1,
                        'Note3_Cumulative': 2,
                        'Note4_Cumulative': 3
                    }

                    return [replacements.get(item, item) for item in lst]

                # Example usage
                input_list = ['Note1_Cumulative', 'Note2_Cumulative', 'Other', 'Note3_Cumulative', 'Note4_Cumulative']
                input_list = result
                output_list = replace_cumulative_notes(input_list)
                original_list =notes[index + 1]
                desired_length = 4

                # Create a new list with '-' as placeholders
                modified_list = ['-'] * desired_length

                # Insert the original list elements at their respective indexes
                indices = output_list

                # Ensure the indices length matches the original_list length
                for i, item in enumerate(original_list):
                    if i < len(indices):
                        modified_list[indices[i]] = item


                # New value to replace notes[6]
                new_value = modified_list
                # Replace the element at index 6
                notes[index+1] = new_value

                # Print the updated list
                aaa = notes.copy()
            else:
                aaa = notes_and_rests_by_time_.copy()

        def note_to_solfa(note, key):
            solfa_mappings = {
            'C major': {
                'C': 'd', 'D': 'r', 'E': 'm', 'F': 'f', 'G': 's',
                'A': 'l', 'B': 't', 'C#': 'di', 'D#': 'ri', 'F#': 'fi',
                'G#': 'si', 'A#': 'li'
            },
            'C# major': {
                'C#': 'd', 'D#': 'r', 'E#': 'm', 'F#': 'f', 'G#': 's',
                'A#': 'l', 'B#': 't', 'D': 'ra', 'F': 'fa', 'A': 'la'
            },
            'B minor': {
                'B': 'd', 'C#': 'r', 'D': 'm', 'E': 'f', 'F#': 's',
                'G': 'l', 'A': 't', 'E#': 'fi', 'A#': 'ti', 'C': 'ma'
            },
            'A minor': {
                'A': 'd', 'B': 'r', 'C': 'm', 'D': 'f', 'E': 's',
                'F': 'l', 'G': 't', 'C#': 'mi', 'D#': 'fi', 'G#': 'te'
            },
            'A major': {
                'A': 'd', 'B': 'r', 'C#': 'm', 'D': 'f', 'E': 's',
                'F#': 'l', 'G#': 't', 'D#': 'fi', 'G': 'le'
            },
            'D minor': {
                'D': 'd', 'E': 'r', 'F': 'm', 'G': 'f', 'A': 's',
                'B-': 'l', 'C': 't', 'E-': 'ri', 'A-': 'se'
            },
            'G minor': {
                'G': 'd', 'A': 'r', 'B-': 'm', 'C': 'f', 'D': 's',
                'E-': 'l', 'F': 't', 'A-': 'fi', 'D#': 'si'
            },
            'G major': {
                'G': 'd', 'A': 'r', 'B': 'm', 'C': 'f', 'D': 's',
                'E': 'l', 'F#': 't', 'F': 'fi', 'C#': 'fi'
            },
            'E- major': {
                'E-': 'd', 'F': 'r', 'G': 'm', 'A-': 'f', 'B-': 's',
                'C': 'l', 'D': 't', 'A': 'se', 'B': 'ma'
            },
            'C minor': {
                'C': 'd', 'D': 'r', 'E-': 'm', 'F': 'f', 'G': 's',
                'A-': 'l', 'B-': 't', 'E': 'mi', 'A': 'li'
            },
            'B- major': {
                'B-': 'd', 'C': 'r', 'D': 'm', 'E-': 'f', 'F': 's',
                'G': 'l', 'A': 't', 'D#': 'ra', 'F#': 'si'
            },
            'A- major': {
                'A-': 'd', 'B-': 'r', 'C': 'm', 'D-': 'f', 'E-': 's',
                'F': 'l', 'G': 't', 'D': 'ma', 'E': 'li'
            },
            'D major': {
                'D': 'd', 'E': 'r', 'F#': 'm', 'G': 'f', 'A': 's',
                'B': 'l', 'C#': 't', 'G#': 'ma', 'E#': 'ri'
            },
            'B- minor': {
                'B-': 'd', 'C': 'r', 'D-': 'm', 'E-': 'f', 'F': 's',
                'G-': 'l', 'A-': 't', 'E': 'mi', 'G': 'fi'
            },
            'F minor': {
                'F': 'd', 'G': 'r', 'A-': 'm', 'B-': 'f', 'C': 's',
                'D-': 'l', 'E-': 't', 'B': 'si', 'G-': 'fi'
            },
            'E minor': {
                'E': 'd', 'F#': 'r', 'G': 'm', 'A': 'f', 'B': 's',
                'C': 'l', 'D': 't', 'A#': 'li', 'G#': 'si'
            },
            'F major': {
                'F': 'd', 'G': 'r', 'A': 'm', 'B-': 'f', 'C': 's',
                'D': 'l', 'E': 't', 'C#': 'fi', 'G#': 'le'
            },
            'E major': {
                'E': 'd', 'F#': 'r', 'G#': 'm', 'A': 'f', 'B': 's',
                'C#': 'l', 'D#': 't', 'A#': 'li', 'B#': 'si'
            }
        }

            mapping = solfa_mappings[key]
            if note == '-':
                return '-'
            note_name, duration = note.split()
            note_name = note_name[:-1]  # Remove the octave number
            solfa = mapping.get(note_name, note_name)
            return f"{solfa} {duration}"

        notes_ = notes
        # Get the key signature
        key_signature = score.analyze('key')

    #
        def capitalize_first_letter(s):
            if s and s[0].islower():
                return s[0].upper() + s[1:]
            return s

        # Example usage
        strin = str(key_signature)
        capitalized_string = capitalize_first_letter(strin)
        music_key = capitalized_string
#
        print(f"The key of the piece is: {key_signature}")
        solfa_notes = [[note_to_solfa(note, key=capitalized_string) for note in chord] for chord in notes_]
        chords = []
        for chord in solfa_notes:
            chords.append(chord)
        notes = chords

        # Remove sublists with all members being '-'
        filtered_notes = [sublist for sublist in notes if sublist.count('-') < 4]

        filtered_notes
        new_data = filtered_notes.copy()
        data = [(index + 1, *row) for index, row in enumerate(new_data)]


        selected_voice_part = request.GET.get('voice_part')
        if selected_voice_part:
            if selected_voice_part == 'All':
                pass
            else:


                voice_map = {
                    'Soprano': 0,
                    'Alto': 1,
                    'Tenor': 2,
                    'Bass': 3
                }

                kogi = selected_voice_part
                voice_num = voice_map.get(kogi)


                # Given music notes
                try:
                    music_notes = notes_
                    # print(music_notes)
                except NameError:
                    music_notes = notes_.copy()
                    print(f'music notes are except {music_notes}')
                note_a = music_notes
                # Remove empty sublists
                filtered_notes = [sublist for sublist in note_a if sublist]

                music_notes = filtered_notes.copy()
                # print('Ongoing')
                # print(music_notes)
                # Create a stream
                melody = stream.Stream()
                tempo_num = request.session.get('tempo_num', None)

                # Extract and add the first note from each sublist
                for sublist in music_notes:
                    note_str = sublist[voice_num]  # First member of each sublist
                    if note_str == '-':
                        pass
                    else:

                        pitch, duration = note_str.split()  # Split into pitch and duration
                        duration = float(duration)  # Convert duration to float
                        # Create a note object and add it to the stream
                        n = note.Note(pitch)
                        n.quarterLength = duration*tempo_num
                        melody.append(n)

                # Show (and play) the stream
                # melody.show('midi')

                def generate_random_word():
                    letters = string.ascii_lowercase
                    return ''.join(random.choice(letters) for _ in range(4))

                random_word = generate_random_word()
                midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
                # score.write('midi', fp=midi_file_path)
                request.session['random_word'] = random_word
                midi_messages = 1
                path = f"/home/kofi532/asedachorale/adom/templates/tunes/{hymn_number}.xml"
                # score = music21.converter.parse(path)
                melody.write('midi', fp=midi_file_path)
                # hymn_data = fetch_hymn_from_file_ang(hymn_number)


        if hymn_data:
            hymn_data = re.sub(r'(?<!HYMN\s)(\d+)(?=\s)', r'<br><br> \1', hymn_data)
            aa = type(hymn_data)
            # Retrieve the AudioRecord for the given hymn_number and logged-in user, if it exists
            random_letters = None
            # print(f"1this is the randomess {hymn_number}")
            if request.user.is_authenticated:
                # print('hemmy')
                try:
                    audio_record = AudioRecord.objects.get(user=request.user, hymn_number='mhb'+hymn_number)
                    random_letters = audio_record.random_letters
                    request.session['random_letters'] = random_letters
                    # print(f"this is the randomess {random_letters}")
                except AudioRecord.DoesNotExist:
                    random_letters = None
                return render(request, 'hymn_display_meth.html', {'usernamee':usernamee,'hymn_number':hymn_number, 'hymn_data': hymn_data, 'random_letters':random_letters, 'data':data, 'music_key': music_key, 'selected_voice_part': selected_voice_part, 'hymn_numbers': hymn_numbers})
            return render(request, 'hymn_display_meth.html', {'usernamee':usernamee,'hymn_number':hymn_number, 'hymn_data': hymn_data, 'data':data, 'music_key': music_key, 'selected_voice_part': selected_voice_part, 'hymn_numbers': hymn_numbers})
        else:
            return render(request, 'hymn_display_meth.html', {'error_message': 'Hymn not found.', 'hymn_numbers': hymn_numbers})
    else:
        return render(request, 'hymn_display_meth.html', {'error_message': 'Please select or enter a hymn number.', 'hymn_numbers': hymn_numbers})







def display_hymn_ang(request):
    def extract_html_file_names(directory):
        # List all files ending with .html
        html_files = [file for file in os.listdir(directory) if file.endswith('.html')]

        # Extract base names without extension
        base_names = [re.match(r'(.+?)\.html', file).group(1) for file in html_files]

        # Sort using a custom key
        def custom_sort_key(name):
            # Split into parts: numbers and non-numbers
            parts = re.split(r'(\d+)', name)
            # Convert numeric parts to integers for correct sorting
            parts = [int(part) if part.isdigit() else part for part in parts]
            return parts

        sorted_base_names = sorted(base_names, key=custom_sort_key)
        return sorted_base_names

    # Example usage:
    directory_path = '/home/kofi532/asedachorale/adom/templates/lyrics_ang' # Replace with your directory path
    html_files_list = extract_html_file_names(directory_path)
    hymn_numbers = html_files_list  # Define the list of hymn numbers
    hymn_number = request.GET.get('hymn_number')


##
    if hymn_number is not None:
        print('there is the')
        print(type(hymn_number))
        print((hymn_number))
        # hymn_number = hymn_number.replace('mhb', '')
        # hymn_number = str(hymn_number)
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        request.session['number_ofhymn'] = 'am'+hymn_number

        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/anglican_tunes/{hymn_number}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)
        hymn_data = fetch_hymn_from_file_ang(hymn_number)
        # Initialize a list to store notes and rests at each point in time
        notes_and_rests_by_time = []
        notes_and_rests_by_time_ = []

        # Get all the notes, chords, and rests from the score
        all_notes = score.flat.getElementsByClass(music21.note.GeneralNote)

        # Create a dictionary to group elements by their starting offset
        elements_by_offset = {}

        # Iterate through the notes, chords, and rests and group them by offset
        for element in all_notes:
            offset = element.offset
            if offset not in elements_by_offset:
                elements_by_offset[offset] = []
            elements_by_offset[offset].append(element)

        # Sort the offsets in ascending order
        sorted_offsets = sorted(elements_by_offset.keys())

        notss = []

        # Iterate through the sorted offsets and collect notes and rests at each point in time
        for offset in sorted_offsets:
            elements = elements_by_offset[offset]
            notes_and_rests = []
            nots=[]

            for element in elements:
                if isinstance(element, music21.note.Note):
                    pitch = element.pitch
                    parts = re.split(r'(\d+)', str(pitch))
                    modified_item = ''.join(parts)
                    pitch = modified_item
                    notes_and_rests.append(f"{pitch}") # {element.duration.quarterLength}
                    nots.append(f"{pitch} {element.duration.quarterLength}")

                elif isinstance(element, music21.chord.Chord):
                    for chord_note in element:
                        chord_pitch = chord_note.pitch
                        parts = re.split(r'(\d+)', str(chord_pitch))
                        modified_item = ''.join(parts)
                        chord_pitch = modified_item
                        notes_and_rests.append(f"{chord_pitch}") # {chord_note.duration.quarterLength}
                        nots.append(f"{chord_pitch} {chord_note.duration.quarterLength}")

                elif isinstance(element, music21.note.Rest):
                    pass
                    # notes_and_rests.append(f"Rest Duration: {element.duration.quarterLength}")

            notes_and_rests_by_time.append(notes_and_rests)
            notes_and_rests_by_time_.append(nots)
            notes = notes_and_rests_by_time_
#
            data = notes
            # Function to extract note and octave
            def get_note_octave(note):
                parts = note.split()
                note_part = parts[0][:-1]
                octave = int(parts[0][-1])
                return note_part, octave

            # Sort each sublist by octave and then by note alphabetically
            sorted_data = [
                sorted(sublist, key=lambda x: (get_note_octave(x)[1], get_note_octave(x)[0]), reverse=True)
                for sublist in data
            ]

            sorted_data
#
            data = sorted_data
            data = notes_and_rests_by_time_
            # Function to remove duplicates if sublist has more than 4 members
            def remove_excess_duplicates(data):
                new_data = []
                for sublist in data:
                    if len(sublist) > 4:
                        seen = set()
                        filtered = []
                        for item in sublist:
                            if item not in seen:
                                seen.add(item)
                                filtered.append(item)
                            elif len(filtered) < 4:
                                filtered.append(item)
                        new_data.append(filtered[:4])
                    else:
                        new_data.append(sublist)
                return new_data

            result = remove_excess_duplicates(data)
            # print(result)
            notes_and_rests_by_time_ = result
            notes_and_rests_by_time_ = result
        # print('fir the check')
        # print(notes_and_rests_by_time_)
        for sublist in notes:
            if len(sublist) < 4:
                # print("A sublist has fewer than 4 items:", sublist)
                # Create DataFrame
                df = pd.DataFrame(notes, columns=['Note1', 'Note2', 'Note3', 'Note4'])

                # Function to extract duration from note string
                def extract_duration(note):
                    if isinstance(note, str):
                        parts = note.split()
                        if len(parts) == 2 and parts[1].replace('.', '').isdigit():
                            return float(parts[1])
                    return 0.0

                # Add cumulative duration columns
                for col in df.columns:
                    df[col + '_Cumulative'] = df[col].apply(extract_duration).cumsum()

                # Display the updated DataFrame
                # print(df)
                # Get the index of the first sublist with less than 4 members
                index = next((i for i, sublist in enumerate(notes) if len(sublist) < 4), None)
                index = index -1
                # print("Index of the first sublist with less than 4 members:", index)
                # Function to check the next sublist after the given index
                def check_next_sublist_length(notes, index):
                    if index + 1 < len(notes):
                        next_sublist = notes[index + 1]
                        return len(next_sublist) < 4
                    return False

                # Check the next sublist
                has_less_than_4_items = check_next_sublist_length(notes, index)
                # print(f"The next sublist after index {index} has less than 4 items: {has_less_than_4_items}")
                # Retrieve the highest cumulative duration and corresponding column names
                def get_highest_cumulative_info(df, index):
                    if index >= 0:
                        # Get the cumulative duration values for the specified row
                        cumulative_values = df.iloc[index, df.columns.str.endswith('_Cumulative')]
                        # Find the maximum value
                        max_duration = cumulative_values.max()
                        # Get the column names with the maximum value
                        columns_with_max_duration = cumulative_values[cumulative_values == max_duration].index.tolist()
                        return max_duration, columns_with_max_duration
                    return None, []

                # Execute the function
                max_duration, columns_with_max_duration = get_highest_cumulative_info(df, index)

                # print(f"Highest cumulative duration at index {index}: {max_duration}")
                # print("Column names with this highest cumulative duration:", columns_with_max_duration)
                # Define the lists
                list1 = ['Note1_Cumulative', 'Note2_Cumulative', 'Note3_Cumulative', 'Note4_Cumulative']
                list2 = columns_with_max_duration

                # Retrieve members in list1 that are not in list2
                result = [item for item in list1 if item not in list2]

                # print(result)  # Output: ['Note2_Cumulative']

                def replace_cumulative_notes(lst):
                    replacements = {
                        'Note1_Cumulative': 0,
                        'Note2_Cumulative': 1,
                        'Note3_Cumulative': 2,
                        'Note4_Cumulative': 3
                    }

                    return [replacements.get(item, item) for item in lst]

                # Example usage
                input_list = ['Note1_Cumulative', 'Note2_Cumulative', 'Other', 'Note3_Cumulative', 'Note4_Cumulative']
                input_list = result
                output_list = replace_cumulative_notes(input_list)
                original_list =notes[index + 1]
                desired_length = 4

                # Create a new list with '-' as placeholders
                modified_list = ['-'] * desired_length

                # Insert the original list elements at their respective indexes
                indices = output_list

                # Ensure the indices length matches the original_list length
                for i, item in enumerate(original_list):
                    if i < len(indices):
                        modified_list[indices[i]] = item


                # New value to replace notes[6]
                new_value = modified_list
                # Replace the element at index 6
                notes[index+1] = new_value

                # Print the updated list
                aaa = notes.copy()
            else:
                aaa = notes_and_rests_by_time_.copy()

        def note_to_solfa(note, key):
            solfa_mappings = {
            'C major': {
                'C': 'd', 'D': 'r', 'E': 'm', 'F': 'f', 'G': 's',
                'A': 'l', 'B': 't', 'C#': 'di', 'D#': 'ri', 'F#': 'fi',
                'G#': 'si', 'A#': 'li'
            },
            'C# major': {
                'C#': 'd', 'D#': 'r', 'E#': 'm', 'F#': 'f', 'G#': 's',
                'A#': 'l', 'B#': 't', 'D': 'ra', 'F': 'fa', 'A': 'la'
            },
            'B minor': {
                'B': 'd', 'C#': 'r', 'D': 'm', 'E': 'f', 'F#': 's',
                'G': 'l', 'A': 't', 'E#': 'fi', 'A#': 'ti', 'C': 'ma'
            },
            'A minor': {
                'A': 'd', 'B': 'r', 'C': 'm', 'D': 'f', 'E': 's',
                'F': 'l', 'G': 't', 'C#': 'mi', 'D#': 'fi', 'G#': 'te'
            },
            'A major': {
                'A': 'd', 'B': 'r', 'C#': 'm', 'D': 'f', 'E': 's',
                'F#': 'l', 'G#': 't', 'D#': 'fi', 'G': 'le'
            },
            'D minor': {
                'D': 'd', 'E': 'r', 'F': 'm', 'G': 'f', 'A': 's',
                'B-': 'l', 'C': 't', 'E-': 'ri', 'A-': 'se'
            },
            'G minor': {
                'G': 'd', 'A': 'r', 'B-': 'm', 'C': 'f', 'D': 's',
                'E-': 'l', 'F': 't', 'A-': 'fi', 'D#': 'si'
            },
            'G major': {
                'G': 'd', 'A': 'r', 'B': 'm', 'C': 'f', 'D': 's',
                'E': 'l', 'F#': 't', 'F': 'fi', 'C#': 'fi'
            },
            'E- major': {
                'E-': 'd', 'F': 'r', 'G': 'm', 'A-': 'f', 'B-': 's',
                'C': 'l', 'D': 't', 'A': 'se', 'B': 'ma'
            },
            'C minor': {
                'C': 'd', 'D': 'r', 'E-': 'm', 'F': 'f', 'G': 's',
                'A-': 'l', 'B-': 't', 'E': 'mi', 'A': 'li'
            },
            'B- major': {
                'B-': 'd', 'C': 'r', 'D': 'm', 'E-': 'f', 'F': 's',
                'G': 'l', 'A': 't', 'D#': 'ra', 'F#': 'si'
            },
            'A- major': {
                'A-': 'd', 'B-': 'r', 'C': 'm', 'D-': 'f', 'E-': 's',
                'F': 'l', 'G': 't', 'D': 'ma', 'E': 'li'
            },
            'D major': {
                'D': 'd', 'E': 'r', 'F#': 'm', 'G': 'f', 'A': 's',
                'B': 'l', 'C#': 't', 'G#': 'ma', 'E#': 'ri'
            },
            'B- minor': {
                'B-': 'd', 'C': 'r', 'D-': 'm', 'E-': 'f', 'F': 's',
                'G-': 'l', 'A-': 't', 'E': 'mi', 'G': 'fi'
            },
            'F minor': {
                'F': 'd', 'G': 'r', 'A-': 'm', 'B-': 'f', 'C': 's',
                'D-': 'l', 'E-': 't', 'B': 'si', 'G-': 'fi'
            },
            'E minor': {
                'E': 'd', 'F#': 'r', 'G': 'm', 'A': 'f', 'B': 's',
                'C': 'l', 'D': 't', 'A#': 'li', 'G#': 'si'
            },
            'F major': {
                'F': 'd', 'G': 'r', 'A': 'm', 'B-': 'f', 'C': 's',
                'D': 'l', 'E': 't', 'C#': 'fi', 'G#': 'le'
            },
            'E major': {
                'E': 'd', 'F#': 'r', 'G#': 'm', 'A': 'f', 'B': 's',
                'C#': 'l', 'D#': 't', 'A#': 'li', 'B#': 'si'
            }
        }

            mapping = solfa_mappings[key]
            if note == '-':
                return '-'
            note_name, duration = note.split()
            note_name = note_name[:-1]  # Remove the octave number
            solfa = mapping.get(note_name, note_name)
            return f"{solfa} {duration}"

        notes_ = notes
        # Get the key signature
        key_signature = score.analyze('key')

    #
        def capitalize_first_letter(s):
            if s and s[0].islower():
                return s[0].upper() + s[1:]
            return s

        # Example usage
        strin = str(key_signature)
        capitalized_string = capitalize_first_letter(strin)
        music_key = capitalized_string
#
        print(f"The key of the piece is: {key_signature}")
        solfa_notes = [[note_to_solfa(note, key=capitalized_string) for note in chord] for chord in notes_]
        chords = []
        for chord in solfa_notes:
            chords.append(chord)
        notes = chords

        # Remove sublists with all members being '-'
        filtered_notes = [sublist for sublist in notes if sublist.count('-') < 4]

        filtered_notes
        new_data = filtered_notes.copy()
        data = [(index + 1, *row) for index, row in enumerate(new_data)]
        tempo = request.GET.get('tempo','1x')

        selected_voice_part = request.GET.get('voice_part')
        if selected_voice_part:
            if selected_voice_part == 'All':
                pass
            else:
                if tempo:
                    tempo_map = {
                        '1x':1,
                        '3x': 0.60,
                        '2x': 0.85,
                        '-2x': 1.30,
                        '-3x': 1.50,
                    }

                    tempo_num = tempo_map.get(tempo)
                    request.session['tempo_num'] = tempo_num
                else:
                    tempo_num = 1
                voice_map = {
                    'Soprano': 0,
                    'Alto': 1,
                    'Tenor': 2,
                    'Bass': 3
                }

                kogi = selected_voice_part
                voice_num = voice_map.get(kogi)


                # Given music notes
                try:
                    music_notes = notes_
                    # print(music_notes)
                except NameError:
                    music_notes = notes_.copy()
                    print(f'music notes are except {music_notes}')
                note_a = music_notes
                # Remove empty sublists
                filtered_notes = [sublist for sublist in note_a if sublist]

                music_notes = filtered_notes.copy()
                print('Ongoing')
                print(music_notes)
                # Create a stream
                melody = stream.Stream()

                # Extract and add the first note from each sublist
                for sublist in music_notes:
                    note_str = sublist[voice_num]  # First member of each sublist
                    if note_str == '-':
                        pass
                    else:

                        pitch, duration = note_str.split()  # Split into pitch and duration
                        duration = float(duration)  # Convert duration to float
                        # Create a note object and add it to the stream
                        n = note.Note(pitch)
                        n.quarterLength = duration*tempo_num
                        melody.append(n)

                # Show (and play) the stream
                # melody.show('midi')

                def generate_random_word():
                    letters = string.ascii_lowercase
                    return ''.join(random.choice(letters) for _ in range(4))

                random_word = generate_random_word()
                midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
                # score.write('midi', fp=midi_file_path)
                request.session['random_word'] = random_word
                midi_messages = 1
                path = f"/home/kofi532/asedachorale/adom/templates/anglican_tunes/{hymn_number}.xml"
                # score = music21.converter.parse(path)
                melody.write('midi', fp=midi_file_path)
                # hymn_data = fetch_hymn_from_file_ang(hymn_number)


        if hymn_data:
            hymn_data = re.sub(r'(?<!HYMN\s)(\d+)(?=\s)', r'<br><br> \1', hymn_data)
            aa = type(hymn_data)
            # Retrieve the AudioRecord for the given hymn_number and logged-in user, if it exists
            random_letters = None
            # print(f"1this is the randomess {hymn_number}")
            if request.user.is_authenticated:
                # print('hemmy')
                try:
                    audio_record = AudioRecord.objects.get(user=request.user, hymn_number='am'+hymn_number)
                    random_letters = audio_record.random_letters
                    request.session['hymn_number'] = 'am'+hymn_number
                    request.session['random_letters'] = random_letters
                    # print(f"this is the randomess {random_letters}")
                except AudioRecord.DoesNotExist:
                    random_letters = None
                return render(request, 'hymn_display_ang.html', {'hymn_number':hymn_number, 'hymn_data': hymn_data, 'random_letters':random_letters, 'data':data, 'music_key': music_key, 'selected_voice_part': selected_voice_part, 'hymn_numbers': hymn_numbers})
            return render(request, 'hymn_display_ang.html', {'hymn_number':hymn_number, 'hymn_data': hymn_data, 'data':data, 'music_key': music_key, 'selected_voice_part': selected_voice_part, 'hymn_numbers': hymn_numbers})
        else:
            return render(request, 'hymn_display_ang.html', {'error_message': 'Hymn not found.', 'hymn_numbers': hymn_numbers})
    else:
        return render(request, 'hymn_display_ang.html', {'error_message': 'Please select or enter a hymn number.', 'hymn_numbers': hymn_numbers})



def display_hymn_ang_ang(request):
    usernamee = request.session.get('username')
    request.session['joining'] = 'true'
    recording_code = request.session.get('recording_code', None)
    # number_ofhymn = request.session.get('number_ofhymn', None)
    print(f'<<<join_group_recording {recording_code}')
    request.session['recording_code'] = recording_code
    request.session['random_letters'] = recording_code
    def extract_html_file_names(directory):
        # List all files ending with .html
        html_files = [file for file in os.listdir(directory) if file.endswith('.html')]

        # Extract base names without extension
        base_names = [re.match(r'(.+?)\.html', file).group(1) for file in html_files]

        # Sort using a custom key
        def custom_sort_key(name):
            # Split into parts: numbers and non-numbers
            parts = re.split(r'(\d+)', name)
            # Convert numeric parts to integers for correct sorting
            parts = [int(part) if part.isdigit() else part for part in parts]
            return parts

        sorted_base_names = sorted(base_names, key=custom_sort_key)
        return sorted_base_names

    # Example usage:
    directory_path = '/home/kofi532/asedachorale/adom/templates/lyrics_ang' # Replace with your directory path
    html_files_list = extract_html_file_names(directory_path)
    hymn_numbers = html_files_list  # Define the list of hymn numbers
    number_ofhymn = request.session.get('number_ofhymn', None)
    hymn_number = str(number_ofhymn)
    hymn_number = hymn_number.replace('mhb', '')
    hymn_number = hymn_number.replace('am', '')

##
    if hymn_number is not None:
        # number_hymn = hymn_number.copy()
        print('there is the')
        print(type(hymn_number))
        print((hymn_number))
        # hymn_number = hymn_number.replace('mhb', '')
        # hymn_number = str(hymn_number)
        def generate_random_word():
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(4))

        random_word = generate_random_word()
        midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
        # score.write('midi', fp=midi_file_path)
        request.session['random_word'] = random_word
        request.session['number_ofhymn'] = 'am'+hymn_number

        midi_messages = 1
        path = f"/home/kofi532/asedachorale/adom/templates/anglican_tunes/{hymn_number}.xml"
        score = music21.converter.parse(path)
        score.write('midi', fp=midi_file_path)
        hymn_data = fetch_hymn_from_file_ang(hymn_number)
        # Initialize a list to store notes and rests at each point in time
        notes_and_rests_by_time = []
        notes_and_rests_by_time_ = []

        # Get all the notes, chords, and rests from the score
        all_notes = score.flat.getElementsByClass(music21.note.GeneralNote)

        # Create a dictionary to group elements by their starting offset
        elements_by_offset = {}

        # Iterate through the notes, chords, and rests and group them by offset
        for element in all_notes:
            offset = element.offset
            if offset not in elements_by_offset:
                elements_by_offset[offset] = []
            elements_by_offset[offset].append(element)

        # Sort the offsets in ascending order
        sorted_offsets = sorted(elements_by_offset.keys())

        notss = []

        # Iterate through the sorted offsets and collect notes and rests at each point in time
        for offset in sorted_offsets:
            elements = elements_by_offset[offset]
            notes_and_rests = []
            nots=[]

            for element in elements:
                if isinstance(element, music21.note.Note):
                    pitch = element.pitch
                    parts = re.split(r'(\d+)', str(pitch))
                    modified_item = ''.join(parts)
                    pitch = modified_item
                    notes_and_rests.append(f"{pitch}") # {element.duration.quarterLength}
                    nots.append(f"{pitch} {element.duration.quarterLength}")

                elif isinstance(element, music21.chord.Chord):
                    for chord_note in element:
                        chord_pitch = chord_note.pitch
                        parts = re.split(r'(\d+)', str(chord_pitch))
                        modified_item = ''.join(parts)
                        chord_pitch = modified_item
                        notes_and_rests.append(f"{chord_pitch}") # {chord_note.duration.quarterLength}
                        nots.append(f"{chord_pitch} {chord_note.duration.quarterLength}")

                elif isinstance(element, music21.note.Rest):
                    pass
                    # notes_and_rests.append(f"Rest Duration: {element.duration.quarterLength}")

            notes_and_rests_by_time.append(notes_and_rests)
            notes_and_rests_by_time_.append(nots)
            notes = notes_and_rests_by_time_
#
            data = notes
            # Function to extract note and octave
            def get_note_octave(note):
                parts = note.split()
                note_part = parts[0][:-1]
                octave = int(parts[0][-1])
                return note_part, octave

            # Sort each sublist by octave and then by note alphabetically
            sorted_data = [
                sorted(sublist, key=lambda x: (get_note_octave(x)[1], get_note_octave(x)[0]), reverse=True)
                for sublist in data
            ]

            sorted_data
#
            data = sorted_data
            data = notes_and_rests_by_time_
            # Function to remove duplicates if sublist has more than 4 members
            def remove_excess_duplicates(data):
                new_data = []
                for sublist in data:
                    if len(sublist) > 4:
                        seen = set()
                        filtered = []
                        for item in sublist:
                            if item not in seen:
                                seen.add(item)
                                filtered.append(item)
                            elif len(filtered) < 4:
                                filtered.append(item)
                        new_data.append(filtered[:4])
                    else:
                        new_data.append(sublist)
                return new_data

            result = remove_excess_duplicates(data)
            # print(result)
            notes_and_rests_by_time_ = result
            notes_and_rests_by_time_ = result
        # print('fir the check')
        # print(notes_and_rests_by_time_)
        for sublist in notes:
            if len(sublist) < 4:
                # print("A sublist has fewer than 4 items:", sublist)
                # Create DataFrame
                df = pd.DataFrame(notes, columns=['Note1', 'Note2', 'Note3', 'Note4'])

                # Function to extract duration from note string
                def extract_duration(note):
                    if isinstance(note, str):
                        parts = note.split()
                        if len(parts) == 2 and parts[1].replace('.', '').isdigit():
                            return float(parts[1])
                    return 0.0

                # Add cumulative duration columns
                for col in df.columns:
                    df[col + '_Cumulative'] = df[col].apply(extract_duration).cumsum()

                # Display the updated DataFrame
                # print(df)
                # Get the index of the first sublist with less than 4 members
                index = next((i for i, sublist in enumerate(notes) if len(sublist) < 4), None)
                index = index -1
                # print("Index of the first sublist with less than 4 members:", index)
                # Function to check the next sublist after the given index
                def check_next_sublist_length(notes, index):
                    if index + 1 < len(notes):
                        next_sublist = notes[index + 1]
                        return len(next_sublist) < 4
                    return False

                # Check the next sublist
                has_less_than_4_items = check_next_sublist_length(notes, index)
                # print(f"The next sublist after index {index} has less than 4 items: {has_less_than_4_items}")
                # Retrieve the highest cumulative duration and corresponding column names
                def get_highest_cumulative_info(df, index):
                    if index >= 0:
                        # Get the cumulative duration values for the specified row
                        cumulative_values = df.iloc[index, df.columns.str.endswith('_Cumulative')]
                        # Find the maximum value
                        max_duration = cumulative_values.max()
                        # Get the column names with the maximum value
                        columns_with_max_duration = cumulative_values[cumulative_values == max_duration].index.tolist()
                        return max_duration, columns_with_max_duration
                    return None, []

                # Execute the function
                max_duration, columns_with_max_duration = get_highest_cumulative_info(df, index)

                # print(f"Highest cumulative duration at index {index}: {max_duration}")
                # print("Column names with this highest cumulative duration:", columns_with_max_duration)
                # Define the lists
                list1 = ['Note1_Cumulative', 'Note2_Cumulative', 'Note3_Cumulative', 'Note4_Cumulative']
                list2 = columns_with_max_duration

                # Retrieve members in list1 that are not in list2
                result = [item for item in list1 if item not in list2]

                # print(result)  # Output: ['Note2_Cumulative']

                def replace_cumulative_notes(lst):
                    replacements = {
                        'Note1_Cumulative': 0,
                        'Note2_Cumulative': 1,
                        'Note3_Cumulative': 2,
                        'Note4_Cumulative': 3
                    }

                    return [replacements.get(item, item) for item in lst]

                # Example usage
                input_list = ['Note1_Cumulative', 'Note2_Cumulative', 'Other', 'Note3_Cumulative', 'Note4_Cumulative']
                input_list = result
                output_list = replace_cumulative_notes(input_list)
                original_list =notes[index + 1]
                desired_length = 4

                # Create a new list with '-' as placeholders
                modified_list = ['-'] * desired_length

                # Insert the original list elements at their respective indexes
                indices = output_list

                # Ensure the indices length matches the original_list length
                for i, item in enumerate(original_list):
                    if i < len(indices):
                        modified_list[indices[i]] = item


                # New value to replace notes[6]
                new_value = modified_list
                # Replace the element at index 6
                notes[index+1] = new_value

                # Print the updated list
                aaa = notes.copy()
            else:
                aaa = notes_and_rests_by_time_.copy()

        def note_to_solfa(note, key):
            solfa_mappings = {
            'C major': {
                'C': 'd', 'D': 'r', 'E': 'm', 'F': 'f', 'G': 's',
                'A': 'l', 'B': 't', 'C#': 'di', 'D#': 'ri', 'F#': 'fi',
                'G#': 'si', 'A#': 'li'
            },
            'C# major': {
                'C#': 'd', 'D#': 'r', 'E#': 'm', 'F#': 'f', 'G#': 's',
                'A#': 'l', 'B#': 't', 'D': 'ra', 'F': 'fa', 'A': 'la'
            },
            'B minor': {
                'B': 'd', 'C#': 'r', 'D': 'm', 'E': 'f', 'F#': 's',
                'G': 'l', 'A': 't', 'E#': 'fi', 'A#': 'ti', 'C': 'ma'
            },
            'A minor': {
                'A': 'd', 'B': 'r', 'C': 'm', 'D': 'f', 'E': 's',
                'F': 'l', 'G': 't', 'C#': 'mi', 'D#': 'fi', 'G#': 'te'
            },
            'A major': {
                'A': 'd', 'B': 'r', 'C#': 'm', 'D': 'f', 'E': 's',
                'F#': 'l', 'G#': 't', 'D#': 'fi', 'G': 'le'
            },
            'D minor': {
                'D': 'd', 'E': 'r', 'F': 'm', 'G': 'f', 'A': 's',
                'B-': 'l', 'C': 't', 'E-': 'ri', 'A-': 'se'
            },
            'G minor': {
                'G': 'd', 'A': 'r', 'B-': 'm', 'C': 'f', 'D': 's',
                'E-': 'l', 'F': 't', 'A-': 'fi', 'D#': 'si'
            },
            'G major': {
                'G': 'd', 'A': 'r', 'B': 'm', 'C': 'f', 'D': 's',
                'E': 'l', 'F#': 't', 'F': 'fi', 'C#': 'fi'
            },
            'E- major': {
                'E-': 'd', 'F': 'r', 'G': 'm', 'A-': 'f', 'B-': 's',
                'C': 'l', 'D': 't', 'A': 'se', 'B': 'ma'
            },
            'C minor': {
                'C': 'd', 'D': 'r', 'E-': 'm', 'F': 'f', 'G': 's',
                'A-': 'l', 'B-': 't', 'E': 'mi', 'A': 'li'
            },
            'B- major': {
                'B-': 'd', 'C': 'r', 'D': 'm', 'E-': 'f', 'F': 's',
                'G': 'l', 'A': 't', 'D#': 'ra', 'F#': 'si'
            },
            'A- major': {
                'A-': 'd', 'B-': 'r', 'C': 'm', 'D-': 'f', 'E-': 's',
                'F': 'l', 'G': 't', 'D': 'ma', 'E': 'li'
            },
            'D major': {
                'D': 'd', 'E': 'r', 'F#': 'm', 'G': 'f', 'A': 's',
                'B': 'l', 'C#': 't', 'G#': 'ma', 'E#': 'ri'
            },
            'B- minor': {
                'B-': 'd', 'C': 'r', 'D-': 'm', 'E-': 'f', 'F': 's',
                'G-': 'l', 'A-': 't', 'E': 'mi', 'G': 'fi'
            },
            'F minor': {
                'F': 'd', 'G': 'r', 'A-': 'm', 'B-': 'f', 'C': 's',
                'D-': 'l', 'E-': 't', 'B': 'si', 'G-': 'fi'
            },
            'E minor': {
                'E': 'd', 'F#': 'r', 'G': 'm', 'A': 'f', 'B': 's',
                'C': 'l', 'D': 't', 'A#': 'li', 'G#': 'si'
            },
            'F major': {
                'F': 'd', 'G': 'r', 'A': 'm', 'B-': 'f', 'C': 's',
                'D': 'l', 'E': 't', 'C#': 'fi', 'G#': 'le'
            },
            'E major': {
                'E': 'd', 'F#': 'r', 'G#': 'm', 'A': 'f', 'B': 's',
                'C#': 'l', 'D#': 't', 'A#': 'li', 'B#': 'si'
            }
        }

            mapping = solfa_mappings[key]
            if note == '-':
                return '-'
            note_name, duration = note.split()
            note_name = note_name[:-1]  # Remove the octave number
            solfa = mapping.get(note_name, note_name)
            return f"{solfa} {duration}"

        notes_ = notes
        # Get the key signature
        key_signature = score.analyze('key')

    #
        def capitalize_first_letter(s):
            if s and s[0].islower():
                return s[0].upper() + s[1:]
            return s

        # Example usage
        strin = str(key_signature)
        capitalized_string = capitalize_first_letter(strin)
        music_key = capitalized_string
#
        print(f"The key of the piece is: {key_signature}")
        solfa_notes = [[note_to_solfa(note, key=capitalized_string) for note in chord] for chord in notes_]
        chords = []
        for chord in solfa_notes:
            chords.append(chord)
        notes = chords

        # Remove sublists with all members being '-'
        filtered_notes = [sublist for sublist in notes if sublist.count('-') < 4]

        filtered_notes
        new_data = filtered_notes.copy()
        data = [(index + 1, *row) for index, row in enumerate(new_data)]


        selected_voice_part = request.GET.get('voice_part')
        if selected_voice_part:
            if selected_voice_part == 'All':
                pass
            else:


                voice_map = {
                    'Soprano': 0,
                    'Alto': 1,
                    'Tenor': 2,
                    'Bass': 3
                }

                kogi = selected_voice_part
                voice_num = voice_map.get(kogi)


                # Given music notes
                try:
                    music_notes = notes_
                    # print(music_notes)
                except NameError:
                    music_notes = notes_.copy()
                    print(f'music notes are except {music_notes}')
                note_a = music_notes
                # Remove empty sublists
                filtered_notes = [sublist for sublist in note_a if sublist]

                music_notes = filtered_notes.copy()
                # print('Ongoing')
                # print(music_notes)
                # Create a stream
                melody = stream.Stream()
                tempo_num = request.session.get('tempo_num', None)

                # Extract and add the first note from each sublist
                for sublist in music_notes:
                    note_str = sublist[voice_num]  # First member of each sublist
                    if note_str == '-':
                        pass
                    else:

                        pitch, duration = note_str.split()  # Split into pitch and duration
                        duration = float(duration)  # Convert duration to float
                        # Create a note object and add it to the stream
                        n = note.Note(pitch)
                        n.quarterLength = duration*tempo_num
                        melody.append(n)

                # Show (and play) the stream
                # melody.show('midi')

                def generate_random_word():
                    letters = string.ascii_lowercase
                    return ''.join(random.choice(letters) for _ in range(4))

                random_word = generate_random_word()
                midi_file_path = f'/home/kofi532/asedachorale/media/{random_word}.mid'
                # score.write('midi', fp=midi_file_path)
                request.session['random_word'] = random_word
                midi_messages = 1
                path = f"/home/kofi532/asedachorale/adom/templates/anglican_tunes/{hymn_number}.xml"
                # score = music21.converter.parse(path)
                melody.write('midi', fp=midi_file_path)
                # hymn_data = fetch_hymn_from_file_ang(hymn_number)


        if hymn_data:
            hymn_data = re.sub(r'(?<!HYMN\s)(\d+)(?=\s)', r'<br><br> \1', hymn_data)
            aa = type(hymn_data)
            # Retrieve the AudioRecord for the given hymn_number and logged-in user, if it exists
            random_letters = None
            # print(f"1this is the randomess {hymn_number}")
            if request.user.is_authenticated:
                # print('hemmy')
                try:
                    audio_record = AudioRecord.objects.get(user=request.user, hymn_number='am'+hymn_number)
                    random_letters = audio_record.random_letters
                    request.session['random_letters'] = random_letters
                    # print(f"this is the randomess {random_letters}")
                except AudioRecord.DoesNotExist:
                    random_letters = None
                return render(request, 'hymn_display_ang_ang.html', {'usernamee':usernamee,'hymn_number':hymn_number, 'hymn_data': hymn_data, 'random_letters':random_letters, 'data':data, 'music_key': music_key, 'selected_voice_part': selected_voice_part, 'hymn_numbers': hymn_numbers})
            return render(request, 'hymn_display_ang_ang.html', {'usernamee':usernamee,'hymn_number':hymn_number, 'hymn_data': hymn_data, 'data':data, 'music_key': music_key, 'selected_voice_part': selected_voice_part, 'hymn_numbers': hymn_numbers})
        else:
            return render(request, 'hymn_display_ang.html', {'error_message': 'Hymn not found.', 'hymn_numbers': hymn_numbers})
    else:
        return render(request, 'hymn_display_ang.html', {'error_message': 'Please select or enter a hymn number.', 'hymn_numbers': hymn_numbers})



def ruler_view(request, hymn_content):
    try:

        file_path = r"/home/kofi532/asedachorale/static/hymns.json"

        def get_title_by_content(file_path, content_to_find):
            try:
                # Open and load the JSON file
                with open(file_path, 'r', encoding='utf-8') as file:
                    hymns = json.load(file)

                # Search for the title with the matching content
                for hymn in hymns:
                    if hymn['content'] == content_to_find:
                        return hymn['title']

                # If no match is found
                return "Content not found in the file."

            except Exception as e:
                return f"An error occurred: {e}"

        # Example content to find
        content = str(hymn_content)

        # Retrieve the related title
        title = get_title_by_content(file_path, content)
        # print(f"The title related to the content is: {title}")
        hymn_number = str(title)






        hymn_number = str(hymn_number)



        hymn_titler = request.session.get('hymnTitle')
        hymn_number = hymn_number

        # Path to the XML file
        file_path = f"/home/kofi532/asedachorale/adom/templates/tunes/{hymn_number}.xml"



        # Path to the JSON file
        json_file_path = r"/home/kofi532/asedachorale/static/hymns.json"

        # Hymn identifier to search for
        hymn_identifier = hymn_number

        try:
            # Load the JSON data
            with open(json_file_path, 'r', encoding='utf-8') as file:
                hymns = json.load(file)

            # Find the hymn content by identifier
            hymn_content = next((hymn["content"] for hymn in hymns if hymn["title"] == hymn_identifier), None)

            if hymn_content:
                # Correct special characters
                corrected_content = hymn_content.replace("Â", "'")
                print(f"Content of {hymn_identifier}:\n{corrected_content}")
            else:
                print(f"Hymn {hymn_identifier} not found in the file.")
        except Exception as e:
            print(f"An error occurred: {e}")


        # Load the score
        score = converter.parse(file_path)
        key_signature = score.analyze('key')


        # score.write('midi', fp=midi_file_path)
        # Initialize a list to store notes and rests at each point in time
        notes_and_rests_by_time = []
        notes_and_rests_by_time_ = []

        # Get all the notes, chords, and rests from the score
        all_notes = score.flat.getElementsByClass(music21.note.GeneralNote)

        # Create a dictionary to group elements by their starting offset
        elements_by_offset = {}

        # Iterate through the notes, chords, and rests and group them by offset
        for element in all_notes:
            offset = element.offset
            if offset not in elements_by_offset:
                elements_by_offset[offset] = []
            elements_by_offset[offset].append(element)

        # Sort the offsets in ascending order
        sorted_offsets = sorted(elements_by_offset.keys())

        notss = []

        # Iterate through the sorted offsets and collect notes and rests at each point in time
        for offset in sorted_offsets:
            elements = elements_by_offset[offset]
            notes_and_rests = []
            nots=[]

            for element in elements:
                if isinstance(element, music21.note.Note):
                    pitch = element.pitch
                    parts = re.split(r'(\d+)', str(pitch))
                    modified_item = ''.join(parts)
                    pitch = modified_item
                    notes_and_rests.append(f"{pitch}") # {element.duration.quarterLength}
                    nots.append(f"{pitch} {element.duration.quarterLength}")

                elif isinstance(element, music21.chord.Chord):
                    for chord_note in element:
                        chord_pitch = chord_note.pitch
                        parts = re.split(r'(\d+)', str(chord_pitch))
                        modified_item = ''.join(parts)
                        chord_pitch = modified_item
                        notes_and_rests.append(f"{chord_pitch}") # {chord_note.duration.quarterLength}
                        nots.append(f"{chord_pitch} {chord_note.duration.quarterLength}")

                elif isinstance(element, music21.note.Rest):
                    pass
                    # notes_and_rests.append(f"Rest Duration: {element.duration.quarterLength}")

            notes_and_rests_by_time.append(notes_and_rests)
            notes_and_rests_by_time_.append(nots)



            # Helper function to calculate the pitch value for sorting
            def get_pitch_value(note: str) -> int:
                pitch_map = {
                    'A': 0, 'A#': 1, 'B-': 1, 'B': 2,'B#': 3, 'C-': 2,'C': 3, 'C#': 4, 'D-': 4, 'D': 5, 'D#': 6, 'E-': 6, 'E': 7, 'E#': 8, 'F-': 7,'F': 8, 'F#': 9, 'G-': 9, 'G': 10, 'G#': 11, 'A-': 11
                }  # Start from A and include flats and sharps
                parts = note.split()
                pitch, octave = parts[0][:-1], int(parts[0][-1])
                return octave * 12 + pitch_map[pitch]  # Compute total pitch value

            def sort_music_notes(data: List[List[str]]) -> List[List[str]]:
                sorted_data = []
                for sublist in data:
                    # Remove items with value '-'
                    cleaned_notes = [item for item in sublist if item != '-']
                    # Sort items in descending order of pitch
                    sorted_sublist = sorted(cleaned_notes, key=get_pitch_value, reverse=True)
                    sorted_data.append(sorted_sublist)
                return sorted_data

            # Example input data
            data = notes_and_rests_by_time_

            # Process and print sorted data
            sorted_data = sort_music_notes(data)
            print(sorted_data)
            notes_and_rests_by_time_ = sorted_data
            notes = notes_and_rests_by_time_

        #
            data = notes
            # Function to extract note and octave
            def get_note_octave(note):
                parts = note.split()
                note_part = parts[0][:-1]
                octave = int(parts[0][-1])
                return note_part, octave

            # Sort each sublist by octave and then by note alphabetically
            sorted_data = [
                sorted(sublist, key=lambda x: (get_note_octave(x)[1], get_note_octave(x)[0]), reverse=True)
                for sublist in data
            ]

            sorted_data
        #
            data = sorted_data
            data = notes_and_rests_by_time_



        data = data
        # Remove '-' members and empty sublists
        filtered_datad = [
            [item for item in sublist if item != '-']
            for sublist in data if sublist and '-' in sublist or sublist
        ]

        print(filtered_datad)
        data = filtered_datad
        # Truncate sublists with more than four members
        processed_data = [sublist[:4] for sublist in data]

        print(processed_data)

        # Given list
        notes_list = processed_data
        # Calculate total durations
        total_durations = [sum(float(note.split()[1]) for note in sublist) for sublist in notes_list]

        # Result
        print(total_durations)
        # Initial list of floats
        float_list = total_durations

        # List to store indices of numbers that are not multiples of 4
        non_multiples_of_4_indices = []

        # Set to track indices that have already been used in a calculation
        used_indices = set()

        # Iterate through the list
        for i, float_in in enumerate(float_list):
            # Skip if the current index has been used
            if i in used_indices:
                continue

            # Skip if the current number is already a multiple of 4
            if float_in % 4 == 0:
                continue

            # Start with the current value
            sum_with_next = float_in
            used_indices.add(i)  # Mark this index as used

            # Add the next member if it exists and has not been used
            if i + 1 < len(float_list) and (i + 1) not in used_indices:
                sum_with_next += float_list[i + 1]
                used_indices.add(i + 1)  # Mark the next index as used

            # Check if the sum with the next is a multiple of 4
            if sum_with_next % 4 == 0:
                continue

            # Add the second next member if it exists and has not been used
            if i + 2 < len(float_list) and (i + 2) not in used_indices:
                sum_with_next += float_list[i + 2]
                used_indices.add(i + 2)  # Mark the second next index as used

            # Check if the sum with the next two is a multiple of 4
            if sum_with_next % 4 != 0:
                non_multiples_of_4_indices.append(i)

        # Print the resulting indices
        print(non_multiples_of_4_indices)
        def update_sublists(processed_data, non_multiples_of_4_indices):
            # Loop through each index in non_multiples_of_4_indices
            for index in non_multiples_of_4_indices:
                # Retrieve the sublist at the given index
                sublist = processed_data[index]

                # Check if the sublist has less than 4 members
                while len(sublist) < 4:
                    sublist.append(sublist[-1])  # Duplicate the last member

                # Update the sublist in the processed_data
                processed_data[index] = sublist

            return processed_data


        # Call the function and print the result
        updated_data = update_sublists(processed_data, non_multiples_of_4_indices)
        print(updated_data)


        # Define the main list
        music_data = updated_data

        # Function to check if durations in a sublist are unequal
        def has_unequal_durations(sublist):
            durations = [item.split()[-1] for item in sublist if item != '-']  # Extract durations, ignoring '-'
            return len(set(durations)) > 1  # Check if there are unequal durations

        # Retrieve sublists with unequal durations and their indices
        unequal_sublists = [(index, sublist) for index, sublist in enumerate(music_data) if has_unequal_durations(sublist)]

        # Output the results
        print("Sublists with unequal durations and their indices:")
        unequal_durations = []
        for index, sublist in unequal_sublists:
            unequal_durations.append(index)
            print(f"Index: {index}, Sublist: {sublist}")

        # Given list of music notes
        music_notes = updated_data

        # Specified indexes
        indexes = unequal_durations

        # Initialize results dictionary to store the highest duration for each index
        highest_durations = {}

        # Iterate through the specified indexes
        for index in indexes:
            try:
                # Retrieve the sublist
                sublist = music_notes[index]

                # Extract the duration from each note and find the maximum
                max_duration = max(float(note.split()[1]) for note in sublist)

                # Store the result in the dictionary
                highest_durations[index] = max_duration
            except IndexError:
                # Handle case where index is out of range
                highest_durations[index] = "Index out of range"

        # Print the results
        print(highest_durations)

        # Original dictionary
        data = highest_durations

        # Extracting float items into a list
        float_values = [value for value in data.values() if isinstance(value, float)]


        # Multiply each member by 4.0
        multiplied_values = [value * 4.0 for value in float_values]

        print("Multiplied values:", multiplied_values)


        print("List of float items:", float_values)

        # Define the list of music notes
        music_notes = updated_data

        # Provided indices and durations
        indices_to_check = unequal_durations
        reference_durations = multiplied_values

        # Function to calculate the total duration of a sublist
        def calculate_duration(sublist):
            return sum(float(note.split()[-1]) for note in sublist)

        # Main logic
        result_indices = []

        for idx, start_index in enumerate(indices_to_check):
            target_duration = reference_durations[idx]
            current_sum = 0.0
            new_indices = []

            for i in range(start_index, len(music_notes)):
                current_sum += calculate_duration(music_notes[i])
                new_indices.append(i)

                if current_sum >= target_duration:
                    break

            result_indices.append(new_indices)

        # Output the result
        print("Resulting indices for each reference duration:", result_indices)


        # Input list
        list_of_sublists = result_indices

        # Extract values from sublists with only one member
        single_member_values = [sublist[0] for sublist in list_of_sublists if len(sublist) == 1]

        print(single_member_values)


        from statistics import mode

        # Original list of music notes
        music_notes = updated_data

        # Retrieve sublist with indexes [2, 3]
        sublist_indexes = single_member_values
        retrieved_sublists = [music_notes[i] for i in sublist_indexes]

        # Process each retrieved sublist
        for index, sublist in zip(sublist_indexes, retrieved_sublists):
            # Extract durations from the sublist
            durations = []
            for note in sublist:
                if note != "-":
                    _, duration = note.split()
                    durations.append(float(duration))

            # Calculate the modal value of durations (rounded to the nearest integer)
            rounded_durations = [round(d) for d in durations]
            modal_value = mode(rounded_durations)

            # Update the durations in the sublist to the modal value
            updated_sublist = []
            for note in sublist:
                if note == "-":
                    updated_sublist.append(note)
                else:
                    note_part, _ = note.split()
                    updated_sublist.append(f"{note_part} {modal_value}.0")

            # Update the original list with the modified sublist
            music_notes[index] = updated_sublist

        # Print the updated list
        print(music_notes)

        # Original list of music notes
        music_notes = music_notes

        # Indexes to remove and re-add
        remove_indexes = result_indices

        # Flatten the indexes for easier processing
        flattened_remove_indexes = [idx for sublist in remove_indexes for idx in sublist]

        # Remove the sublists at the specified indexes
        removed_sublists = {idx: music_notes[idx] for idx in flattened_remove_indexes if idx < len(music_notes)}
        remaining_notes = [note for i, note in enumerate(music_notes) if i not in flattened_remove_indexes]

        # Modify the remaining sublists
        for sublist in remaining_notes:
            if len(sublist) == 3:
                sublist.append(sublist[-1])  # Duplicate the last item
            elif len(sublist) == 2:
                sublist.insert(0, sublist[0])  # Duplicate the first item
                sublist.append(sublist[-1])  # Duplicate the last item

        # Add back the removed sublists at their original indexes
        for idx, sublist in removed_sublists.items():
            if idx < len(remaining_notes):
                remaining_notes.insert(idx, sublist)
            else:
                remaining_notes.append(sublist)  # Add at the end if index is out of range

        # Final modified list
        (remaining_notes)


        music_data = remaining_notes

        # Calculate the sum of durations for each position in the sublists
        def sum_durations(data):
            sums = [0.0, 0.0, 0.0, 0.0]  # Initialize sums for 4 positions
            for sublist in data:
                for i, item in enumerate(sublist):
                    parts = item.split()
                    if len(parts) == 2:  # Ensure there are both note and duration parts
                        try:
                            duration = float(parts[1])
                            sums[i] += duration
                        except ValueError:
                            pass  # Skip items that cannot be converted to float
            return sums

        duration_sums = sum_durations(music_data)

        # Print the sum of durations for each position
        for i, total in enumerate(duration_sums, start=1):
            print(f"Total duration for position {i}: {total}")

        # Main list from which to retrieve sublists
        main_list = remaining_notes
        # Indexes specifying sublist arrangements
        indexes = result_indices

        # Retrieve sublists
        sublists = [[main_list[i] for i in sublist] for sublist in indexes]

        # Print the result
        (sublists)


        news = []
        # Original list of musical notes
        for data in sublists:
            # Process the first sublist to find maximum duration and their positions
            first_sublist = data[0]
            # Extract durations as floats
            durations = [float(note.split()[1]) for note in first_sublist]
            # Find the maximum duration
            max_duration = max(durations)
            # Find all positions with the maximum duration
            max_positions = [index for index, duration in enumerate(durations) if duration == max_duration]

            # Number of positions based on the first sublist
            num_positions = len(first_sublist)

            # Initialize the new data with the first sublist unchanged
            new_data = [first_sublist]

            # Process each subsequent sublist
            for sublist in data[1:]:
                # Initialize a new sublist with '-' placeholders
                new_sublist = ['-'] * num_positions
                # Iterator for the current sublist's elements
                sublist_iter = iter(sublist)
                # Fill in the non-max positions with actual notes
                for i in range(num_positions):
                    if i not in max_positions:
                        try:
                            new_sublist[i] = next(sublist_iter)
                        except StopIteration:
                            # If there are fewer elements, keep '-'
                            new_sublist[i] = '-'
                # Append the transformed sublist to the new data
                new_data.append(new_sublist)

            # Print the transformed list
            news.append(new_data)
            for sublist in new_data:
                print(sublist)

        nested_list = news
        indexes = result_indices

        # Flattening the nested list
        flattened_list = [item for sublist in nested_list for item in sublist]
        flattened_index = [item for sublist in indexes for item in sublist]

        (flattened_index)

        # Define the main list
        main_list = remaining_notes
        # The sublist to be inserted into the main list
        sublist_to_insert = flattened_list

        # List of indexes to replace
        indexes_to_replace = flattened_index

        # Replace the sublists in the main list at the specified indexes
        for idx, sublist in zip(indexes_to_replace, sublist_to_insert):
            main_list[idx] = sublist

        # Print the updated main list to verify
        for i, sublist in enumerate(main_list):
            print(f"Index {i}: {sublist}")


        # Given list of notes with their durations
        music_notes = main_list
        # Initialize sums for each column
        sum_first = 0
        sum_second = 0
        sum_third = 0
        sum_fourth = 0

        # Iterate over each sublist
        for sublist in music_notes:
            # Process each note and duration
            for i, note in enumerate(sublist):
                if note != '-':
                    note, duration = note.split()
                    duration = float(duration)  # Convert duration to float
                    if i == 0:
                        sum_first += duration
                    elif i == 1:
                        sum_second += duration
                    elif i == 2:
                        sum_third += duration
                    elif i == 3:
                        sum_fourth += duration

        # Output the sums
        print(f"Sum of durations for the first item: {sum_first}")
        print(f"Sum of durations for the second item: {sum_second}")
        print(f"Sum of durations for the third item: {sum_third}")
        print(f"Sum of durations for the fourth item: {sum_fourth}")

        data = main_list

        # Remove empty sublists
        filtered_data = [sublist for sublist in data if sublist]

        # Print results
        print("List without empty sublists:", filtered_data)


        # Original list
        data = filtered_data

        # Original list of musical notes
        notes = filtered_data



        # Original list
        data = filtered_data
        # Ensure all sublists have 4 members
        def ensure_four_members(data):
            updated_data = []
            for sublist in data:
                if len(sublist) == 1:
                    # Duplicate the single item three times
                    updated_data.append(sublist * 4)
                else:
                    # Keep the original sublist
                    updated_data.append(sublist)
            return updated_data

        # Update the list
        updated_data = ensure_four_members(data)

        # Print the updated list
        for sublist in updated_data:
            print(sublist)




        notes = updated_data
        data = updated_data



        # Replace the flat sign '-' attached to notes but preserve standalone '-'
        updated_notes = [
            [
                note.replace('-', 'b') if '-' in note and note != '-' else note
                for note in row
            ]
            for row in notes
        ]

        # Print the updated list
        for row in updated_notes:
            print(row)

        # Group elements by position
        grouped = list(zip(*data))

        # Convert tuples to lists
        first_members = list(grouped[0])
        second_members = list(grouped[1])
        third_members = list(grouped[2])
        fourth_members = list(grouped[3])

        # Print results
        print("First members:", first_members)
        print("Second members:", second_members)
        print("Third members:", third_members)
        print("Fourth members:", fourth_members)


        notes_mappings = {
            'C# major': {'C#': '1', 'C': '1.0', 'C-': '1.0', 'D': '2', 'D#': '2.0', 'D-': '2.0',
                        'E': '3', 'E#': '3.0', 'E-': '3.0', 'F': '4', 'F#': '4.0', 'F-': '4.0',
                        'G': '5', 'G#': '5.0', 'G-': '5.0', 'A': '6', 'A#': '6.0', 'A-': '6.0',
                        'B': '7', 'B#': '7.0', 'B-': '7.0'},
            'G major': {'G': '1', 'G#': '1.0', 'G-': '1.0', 'A': '2', 'A#': '2.0', 'A-': '2.0',
                        'B': '3', 'B#': '3.0', 'B-': '3.0', 'C': '4', 'C#': '4.0', 'C-': '4.0',
                        'D': '5', 'D#': '5.0', 'D-': '5.0', 'E': '6', 'E#': '6.0', 'E-': '6.0',
                        'F': '7', 'F#': '7.0', 'F-': '7.0'},
            'D minor': {'D': '1', 'D#': '1.0', 'D-': '1.0', 'E': '2', 'E#': '2.0', 'E-': '2.0',
                        'F': '3', 'F#': '3.0', 'F-': '3.0', 'G': '4', 'G#': '4.0', 'G-': '4.0',
                        'A': '5', 'A#': '5.0', 'A-': '5.0', 'B-': '6', 'B': '6.0', 'B#': '6.0',
                        'C': '7', 'C#': '7.0', 'C-': '7.0'},
            'G minor': {'G': '1', 'G#': '1.0', 'G-': '1.0', 'A': '2', 'A#': '2.0', 'A-': '2.0',
                        'B-': '3', 'B': '3.0', 'B#': '3.0', 'C': '4', 'C#': '4.0', 'C-': '4.0',
                        'D': '5', 'D#': '5.0', 'D-': '5.0', 'E-': '6', 'E': '6.0', 'E#': '6.0',
                        'F': '7', 'F#': '7.0', 'F-': '7.0'},
            'A minor': {'A': '1', 'A#': '1.0', 'A-': '1.0', 'B-': '2', 'B': '2.0', 'B#': '2.0',
                        'C': '3', 'C#': '3.0', 'C-': '3.0', 'D': '4', 'D#': '4.0', 'D-': '4.0',
                        'E': '5', 'E#': '5.0', 'E-': '5.0', 'F': '6', 'F#': '6.0', 'F-': '6.0',
                        'G': '7', 'G#': '7.0', 'G-': '7.0'},
            'C major': {'C': '1', 'C#': '1.0', 'C-': '1.0', 'D': '2', 'D#': '2.0', 'D-': '2.0',
                        'E': '3', 'E#': '3.0', 'E-': '3.0', 'F': '4', 'F#': '4.0', 'F-': '4.0',
                        'G': '5', 'G#': '5.0', 'G-': '5.0', 'A': '6', 'A#': '6.0', 'A-': '6.0',
                        'B': '7', 'B#': '7.0', 'B-': '7.0'},
            'D major': {'D': '1', 'D#': '1.0', 'D-': '1.0', 'E': '2', 'E#': '2.0', 'E-': '2.0',
                        'F#': '3', 'F': '3.0', 'F-': '3.0', 'G': '4', 'G#': '4.0', 'G-': '4.0',
                        'A': '5', 'A#': '5.0', 'A-': '5.0', 'B': '6', 'B#': '6.0', 'B-': '6.0',
                        'C#': '7', 'C': '7.0', 'C-': '7.0'},
            'E major': {'E': '1', 'E#': '1.0', 'E-': '1.0', 'F#': '2', 'F': '2.0', 'F-': '2.0',
                        'G#': '3', 'G': '3.0', 'G-': '3.0', 'A': '4', 'A#': '4.0', 'A-': '4.0',
                        'B': '5', 'B#': '5.0', 'B-': '5.0', 'C#': '6', 'C': '6.0', 'C-': '6.0',
                        'D#': '7', 'D': '7.0', 'D-': '7.0'},
            'F minor': {'F': '1', 'F#': '1.0', 'F-': '1.0', 'G': '2', 'G#': '2.0', 'G-': '2.0',
                        'A-': '3', 'A': '3.0', 'A#': '3.0', 'B-': '4', 'B': '4.0', 'B#': '4.0',
                        'C': '5', 'C#': '5.0', 'C-': '5.0', 'D': '6', 'D#': '6.0', 'D-': '6.0',
                        'E-': '7', 'E': '7.0', 'E#': '7.0'},
            'E- major': {'E-': '1', 'E': '1.0', 'E#': '1.0', 'F': '2', 'F#': '2.0', 'F-': '2.0',
                        'G': '3', 'G#': '3.0', 'G-': '3.0', 'A-': '4', 'A': '4.0', 'A#': '4.0',
                        'B-': '5', 'B': '5.0', 'B#': '5.0', 'C': '6', 'C#': '6.0', 'C-': '6.0',
                        'D': '7', 'D#': '7.0', 'D-': '7.0'},
            'C minor': {'C': '1', 'C#': '1.0', 'C-': '1.0', 'D': '2', 'D#': '2.0', 'D-': '2.0',
                        'E-': '3', 'E': '3.0', 'E#': '3.0', 'F': '4', 'F#': '4.0', 'F-': '4.0',
                        'G': '5', 'G#': '5.0', 'G-': '5.0', 'A-': '6', 'A': '6.0', 'A#': '6.0',
                        'B-': '7', 'B': '7.0', 'B#': '7.0'},
            'B- minor': {'B-': '1', 'B': '1.0', 'B#': '1.0', 'C': '2', 'C#': '2.0', 'C-': '2.0',
                        'D-': '3', 'D': '3.0', 'D#': '3.0', 'E-': '4', 'E': '4.0', 'E#': '4.0',
                        'F': '5', 'F#': '5.0', 'F-': '5.0', 'G': '6', 'G#': '6.0', 'G-': '6.0',
                        'A-': '7', 'A': '7.0', 'A#': '7.0'},
            'B minor': {'B': '1', 'B#': '1.0', 'B-': '1.0', 'C': '2', 'C#': '2.0', 'C-': '2.0',
                        'D': '3', 'D#': '3.0', 'D-': '3.0', 'E': '4', 'E#': '4.0', 'E-': '4.0',
                        'F#': '5', 'F': '5.0', 'F-': '5.0', 'G': '6', 'G#': '6.0', 'G-': '6.0',
                        'A': '7', 'A#': '7.0', 'A-': '7.0'},
            'A- major': {'A-': '1', 'A': '1.0', 'A#': '1.0', 'B-': '2', 'B': '2.0', 'B#': '2.0',
                        'C': '3', 'C#': '3.0', 'C-': '3.0', 'D-': '4', 'D': '4.0', 'D#': '4.0',
                        'E-': '5', 'E': '5.0', 'E#': '5.0', 'F': '6', 'F#': '6.0', 'F-': '6.0',
                        'G': '7', 'G#': '7.0', 'G-': '7.0'},
            'A major': {'A': '1', 'A#': '1.0', 'A-': '1.0', 'B': '2', 'B-': '2.0', 'B#': '2.0',
                        'C#': '3', 'C': '3.0', 'C#': '3.0', 'D': '4', 'D#': '4.0', 'D-': '4.0',
                        'E': '5', 'E-': '5.0', 'E#': '5.0', 'F#': '6', 'F': '6.0', 'F-': '6.0',
                        'G#': '7', 'G': '7.0', 'G-': '7.0'},
            'F major': {'F': '1', 'F#': '1.0', 'F-': '1.0', 'G': '2', 'G#': '2.0', 'G-': '2.0',
                        'A': '3', 'A#': '3.0', 'A-': '3.0', 'B-': '4', 'B': '4.0', 'B#': '4.0',
                        'C': '5', 'C#': '5.0', 'C-': '5.0', 'D': '6', 'D#': '6.0', 'D-': '6.0',
                        'E': '7', 'E-': '7.0', 'E#': '7.0'},
            'B- major': {'B-': '1', 'B': '1.0', 'B#': '1.0', 'C': '2', 'C#': '2.0', 'C-': '2.0',
                        'D': '3', 'D#': '3.0', 'D-': '3.0', 'E-': '4', 'E': '4.0', 'E#': '4.0',
                        'F': '5', 'F#': '5.0', 'F-': '5.0', 'G': '6', 'G#': '6.0', 'G-': '6.0',
                        'A-': '7', 'A': '7.0', 'A#': '7.0'},
            'E minor': {'E': '1', 'E-': '1.0', 'F': '2', 'F#': '2.0', 'F-': '2.0', 'G': '3',
                        'G#': '3.0', 'G-': '3.0', 'A': '4', 'A#': '4.0', 'A-': '4.0', 'B-': '5',
                        'B': '5.0', 'B#': '5.0', 'C': '6', 'C#': '6.0', 'C-': '6.0', 'D': '7',
                        'D#': '7.0', 'D-': '7.0'}
        }

        # List of notes with durations
        # notes_list = third_members

        # Mapping for the major key used (change this as needed)
        key = str(key_signature)


        # Input string
        input_string = key

        # Capitalize the first letter
        capitalized_string = input_string.capitalize()

        # Print the result
        key = capitalized_string




        # Replace notes with mapped values
        def replace_notes_with_mapping(notes_list, key):
            mapped_notes = notes_mappings[key]
            replaced_list = []

            for note in notes_list:
                if note == '-':
                    replaced_list.append('-')
                else:
                    note_name, duration = note.split(' ')
                    # Remove the octave number from the note name
                    base_note = ''.join([char for char in note_name if not char.isdigit()])
                    if base_note in mapped_notes:
                        mapped_note = mapped_notes[base_note]
                        replaced_list.append(f'{mapped_note} {duration}')
                    else:
                        replaced_list.append(note)  # If the note is not found in the map

            return replaced_list

        # Replace the notes in the list
        replaced_notes_list_1 = replace_notes_with_mapping(first_members, key)
        replaced_notes_list_2 = replace_notes_with_mapping(second_members, key)
        replaced_notes_list_3 = replace_notes_with_mapping(third_members, key)
        replaced_notes_list_4 = replace_notes_with_mapping(fourth_members, key)

        # Output the replaced notes list

        #  Function to process the lists
        def process_notes(notes_list):
            return [
                note.replace('-', 'b') if '-' in note else note
                for note in notes_list if note != '-'
            ]

        # Apply the function to each list
        first_members = process_notes(first_members)
        second_members = process_notes(second_members)
        third_members = process_notes(third_members)
        fourth_members = process_notes(fourth_members)

        # Print the updated lists
        print("First Members:", first_members)
        print("Second Members:", second_members)
        print("Third Members:", third_members)
        print("Fourth Members:", fourth_members)



        # Function to convert list items and group them into sublists
        def process_replaced_notes_list(note_list):
            processed_list = []
            for item in note_list:
                if '-' in item:
                    continue  # Skip items with '-'
                # Split the string into components
                parts = item.split()
                # Convert the first part to an integer and keep the second part as float
                sublist = [int(float(parts[0])), float(parts[1])]
                processed_list.append(sublist)
            return processed_list

        # Process each list
        replaced_notes_list_1 = process_replaced_notes_list(replaced_notes_list_1)
        replaced_notes_list_2 = process_replaced_notes_list(replaced_notes_list_2)
        replaced_notes_list_3 = process_replaced_notes_list(replaced_notes_list_3)
        replaced_notes_list_4 = process_replaced_notes_list(replaced_notes_list_4)

        # Print results
        print("replaced_notes_list_1:", replaced_notes_list_1)
        print("replaced_notes_list_2:", replaced_notes_list_2)
        print("replaced_notes_list_3:", replaced_notes_list_3)
        print("replaced_notes_list_4:", replaced_notes_list_4)


        def process_music_notes(music_notes):
            octaves = []

            # Extract octaves, skipping '-'
            for item in music_notes:
                if '-' in item:
                    continue
                note, _ = item.split()
                octave = int(note[-1])
                octaves.append(octave)

            # Find the modal octave
            modal_octave = Counter(octaves).most_common(1)[0][0]

            # Compare each item's octave to the modal value
            result = []
            for item in music_notes:
                if '-' in item:
                    result.append('-')
                else:
                    note, _ = item.split()
                    octave = int(note[-1])
                    if octave == modal_octave:
                        result.append(7)
                    elif octave == modal_octave - 1:
                        result.append(14)
                    elif octave == modal_octave + 1:
                        result.append(0)

            return result

        # Process each list
        first_members_processed = process_music_notes(first_members)
        second_members_processed = process_music_notes(second_members)
        third_members_processed = process_music_notes(third_members)
        fourth_members_processed = process_music_notes(fourth_members)

        # Print results
        print("First members processed:", first_members_processed)
        print("Second members processed:", second_members_processed)
        print("Third members processed:", third_members_processed)
        print("Fourth members processed:", fourth_members_processed)




        def add_to_first_items(replaced_notes, processed_members):
            result = []
            for note, addition in zip(replaced_notes, processed_members):
                if addition == '-':
                    result.append('-')
                else:
                    sum_value = note[0] + addition
                    result.append([sum_value, note[1]])
            return result

        # Process each list
        replaced_notes_list_1_processed = add_to_first_items(replaced_notes_list_1, first_members_processed)
        replaced_notes_list_2_processed = add_to_first_items(replaced_notes_list_2, second_members_processed)
        replaced_notes_list_3_processed = add_to_first_items(replaced_notes_list_3, third_members_processed)
        replaced_notes_list_4_processed = add_to_first_items(replaced_notes_list_4, fourth_members_processed)

        # Print results
        print("Replaced notes list 1 processed:", replaced_notes_list_1_processed)
        print("Replaced notes list 2 processed:", replaced_notes_list_2_processed)
        print("Replaced notes list 3 processed:", replaced_notes_list_3_processed)
        print("Replaced notes list 4 processed:", replaced_notes_list_4_processed)

        data = replaced_notes_list_1_processed
        total_duration = sum(sublist[1] for sublist in data)

        # Pass the data to the template
        context = {
            'hymn_content': corrected_content,
            'total_duration': str(total_duration),
            'treble': first_members,
            'alto': second_members,
            'tenor': third_members,
            'bass': fourth_members,
            'ball_positions_1': replaced_notes_list_1_processed,
            'ball_positions_2': replaced_notes_list_2_processed,
            'ball_positions_3': replaced_notes_list_3_processed,
            'ball_positions_4': replaced_notes_list_4_processed,
        }
        print(f'Yolo {corrected_content}')




        return render(request, 'of_display.html', context)
    except Exception as e:
        # Log the exception if necessary
        return redirect('/sorry/')


def sorry(request):
    return render(request, 'sorry.html', {})



def hymn_searching(request):

    return render(request, 'index.html')



def display_dashes(request, hymn_content):
    try:
        json_file_path = r"/home/kofi532/asedachorale/staticfiles/hymns.json"

        # Function to find content and dynamically assign specific key values to variables
        def find_content_and_assign_variables_by_title(target_title):
            try:
                # Load the JSON file
                with open(json_file_path, 'r', encoding='utf-8') as file:
                    hymns = json.load(file)

                # Search for the target title
                for hymn in hymns:
                    if hymn.get("title") == target_title:  # Matching by 'title'
                        # Dynamically assign values to variables
                        Key = hymn.get("Key", None)
                        Notes = hymn.get("Notes", None)
                        Title = hymn.get("title", None)
                        Content = hymn.get("content", None)
                        Tune = hymn.get("Tune", None)

                        # Return the variables
                        return {
                            "Key": Key,
                            "Notes": Notes,
                            "Title": Title,
                            "Content": Content,
                            "Tune": Tune
                        }

                # If no match found
                return "No matching title found in the JSON file."

            except Exception as e:
                return f"An error occurred: {e}"

        # Example usage
        target_title = hymn_content  # Example title you are searching for
        result = find_content_and_assign_variables_by_title(target_title)

        if isinstance(result, dict):
            # Accessing the variables
            Key = result["Key"]
            music_keyy = Key
            Notes = result["Notes"]
            Stanza_1 = result["Content"]
            hymn_verse = Stanza_1
            Title = result["Title"]
            Tune = result["Tune"]
            tune_title = Tune

        else:
            pass





        key_signature = Key



        notes_and_rests_by_time_ = Notes



        # Helper function to calculate the pitch value for sorting
        def get_pitch_value(note: str) -> int:
            pitch_map = {
                # 'A': 0, 'A#': 1, 'B-': 1, 'B': 2,'B#': 3, 'C-': 2,'C': 3, 'C#': 4, 'D-': 4, 'D': 5, 'D#': 6, 'E-': 6, 'E': 7, 'E#': 8, 'F-': 7,'F': 8, 'F#': 9, 'G-': 9, 'G': 10, 'G#': 11, 'A-': 11
             'C-': 3,'C': 4, 'C#': 5, 'D-': 5, 'D': 5, 'D#': 7, 'E-': 7, 'E': 8, 'E#': 9, 'F-': 8,'F': 9, 'F#': 10, 'G-': 10, 'G': 11, 'G#': 12,'A': 13, 'A#': 12, 'B-': 12, 'B': 14,'B#': 15, 'A-': 12
            }  # Start from A and include flats and sharps
            parts = note.split()
            pitch, octave = parts[0][:-1], int(parts[0][-1])
            return octave * 12 + pitch_map[pitch]  # Compute total pitch value

        def sort_music_notes(data: List[List[str]]) -> List[List[str]]:
            sorted_data = []
            for sublist in data:
                # Remove items with value '-'
                cleaned_notes = [item for item in sublist if item != '-']
                # Sort items in descending order of pitch
                sorted_sublist = sorted(cleaned_notes, key=get_pitch_value, reverse=True)
                sorted_data.append(sorted_sublist)
            return sorted_data

        # Example input data
        data = notes_and_rests_by_time_

        # Process and print sorted data
        sorted_data = sort_music_notes(data)
        notes_and_rests_by_time_ = sorted_data
        notes = notes_and_rests_by_time_

        #
        data = notes
        # Function to extract note and octave
        def get_note_octave(note):
            parts = note.split()
            note_part = parts[0][:-1]
            octave = int(parts[0][-1])
            return note_part, octave

        # Sort each sublist by octave and then by note alphabetically
        sorted_data = [
            sorted(sublist, key=lambda x: (get_note_octave(x)[1], get_note_octave(x)[0]), reverse=True)
            for sublist in data
        ]

        sorted_data
        #
        data = sorted_data
        data = notes_and_rests_by_time_



        data = data
        # Remove '-' members and empty sublists
        filtered_datad = [
            [item for item in sublist if item != '-']
            for sublist in data if sublist and '-' in sublist or sublist
        ]

        data = filtered_datad
        # Truncate sublists with more than four members
        processed_data = [sublist[:4] for sublist in data]


        # Given list
        notes_list = processed_data
        # Calculate total durations
        total_durations = [sum(float(note.split()[1]) for note in sublist) for sublist in notes_list]

        # Result
        # Initial list of floats
        float_list = total_durations

        # List to store indices of numbers that are not multiples of 4
        non_multiples_of_4_indices = []

        # Set to track indices that have already been used in a calculation
        used_indices = set()

        # Iterate through the list
        for i, float_in in enumerate(float_list):
            # Skip if the current index has been used
            if i in used_indices:
                continue

            # Skip if the current number is already a multiple of 4
            if float_in % 4 == 0:
                continue

            # Start with the current value
            sum_with_next = float_in
            used_indices.add(i)  # Mark this index as used

            # Add the next member if it exists and has not been used
            if i + 1 < len(float_list) and (i + 1) not in used_indices:
                sum_with_next += float_list[i + 1]
                used_indices.add(i + 1)  # Mark the next index as used

            # Check if the sum with the next is a multiple of 4
            if sum_with_next % 4 == 0:
                continue

            # Add the second next member if it exists and has not been used
            if i + 2 < len(float_list) and (i + 2) not in used_indices:
                sum_with_next += float_list[i + 2]
                used_indices.add(i + 2)  # Mark the second next index as used

            # Check if the sum with the next two is a multiple of 4
            if sum_with_next % 4 != 0:
                non_multiples_of_4_indices.append(i)

        # Print the resulting indices
        def update_sublists(processed_data, non_multiples_of_4_indices):
            # Loop through each index in non_multiples_of_4_indices
            for index in non_multiples_of_4_indices:
                # Retrieve the sublist at the given index
                sublist = processed_data[index]

                # Check if the sublist has less than 4 members
                while len(sublist) < 4:
                    sublist.append(sublist[-1])  # Duplicate the last member

                # Update the sublist in the processed_data
                processed_data[index] = sublist

            return processed_data


        # Call the function and print the result
        updated_data = update_sublists(processed_data, non_multiples_of_4_indices)


        # Define the main list
        music_data = updated_data

        # Function to check if durations in a sublist are unequal
        def has_unequal_durations(sublist):
            durations = [item.split()[-1] for item in sublist if item != '-']  # Extract durations, ignoring '-'
            return len(set(durations)) > 1  # Check if there are unequal durations

        # Retrieve sublists with unequal durations and their indices
        unequal_sublists = [(index, sublist) for index, sublist in enumerate(music_data) if has_unequal_durations(sublist)]

        # Output the results
        unequal_durations = []
        for index, sublist in unequal_sublists:
            unequal_durations.append(index)

        # Given list of music notes
        music_notes = updated_data

        # Specified indexes
        indexes = unequal_durations

        # Initialize results dictionary to store the highest duration for each index
        highest_durations = {}

        # Iterate through the specified indexes
        for index in indexes:
            try:
                # Retrieve the sublist
                sublist = music_notes[index]

                # Extract the duration from each note and find the maximum
                max_duration = max(float(note.split()[1]) for note in sublist)

                # Store the result in the dictionary
                highest_durations[index] = max_duration
            except IndexError:
                # Handle case where index is out of range
                highest_durations[index] = "Index out of range"

        # Original dictionary
        data = highest_durations

        # Extracting float items into a list
        float_values = [value for value in data.values() if isinstance(value, float)]


        # Multiply each member by 4.0
        multiplied_values = [value * 4.0 for value in float_values]

        # Define the list of music notes
        music_notes = updated_data

        # Provided indices and durations
        indices_to_check = unequal_durations
        reference_durations = multiplied_values

        # Function to calculate the total duration of a sublist
        def calculate_duration(sublist):
            return sum(float(note.split()[-1]) for note in sublist)

        # Main logic
        result_indices = []

        for idx, start_index in enumerate(indices_to_check):
            target_duration = reference_durations[idx]
            current_sum = 0.0
            new_indices = []

            for i in range(start_index, len(music_notes)):
                current_sum += calculate_duration(music_notes[i])
                new_indices.append(i)

                if current_sum >= target_duration:
                    break

            result_indices.append(new_indices)


        # Input list
        list_of_sublists = result_indices

        # Extract values from sublists with only one member
        single_member_values = [sublist[0] for sublist in list_of_sublists if len(sublist) == 1]

        from statistics import mode

        # Original list of music notes
        music_notes = updated_data

        # Retrieve sublist with indexes [2, 3]
        sublist_indexes = single_member_values
        retrieved_sublists = [music_notes[i] for i in sublist_indexes]

        # Process each retrieved sublist
        for index, sublist in zip(sublist_indexes, retrieved_sublists):
            # Extract durations from the sublist
            durations = []
            for note in sublist:
                if note != "-":
                    _, duration = note.split()
                    durations.append(float(duration))

            # Calculate the modal value of durations (rounded to the nearest integer)
            rounded_durations = [round(d) for d in durations]
            modal_value = mode(rounded_durations)

            # Update the durations in the sublist to the modal value
            updated_sublist = []
            for note in sublist:
                if note == "-":
                    updated_sublist.append(note)
                else:
                    note_part, _ = note.split()
                    updated_sublist.append(f"{note_part} {modal_value}.0")

            # Update the original list with the modified sublist
            music_notes[index] = updated_sublist

        # Original list of music notes
        music_notes = music_notes

        # Indexes to remove and re-add
        remove_indexes = result_indices

        # Flatten the indexes for easier processing
        flattened_remove_indexes = [idx for sublist in remove_indexes for idx in sublist]

        # Remove the sublists at the specified indexes
        removed_sublists = {idx: music_notes[idx] for idx in flattened_remove_indexes if idx < len(music_notes)}
        remaining_notes = [note for i, note in enumerate(music_notes) if i not in flattened_remove_indexes]

        # Modify the remaining sublists
        for sublist in remaining_notes:
            if len(sublist) == 3:
                sublist.append(sublist[-1])  # Duplicate the last item
            elif len(sublist) == 2:
                sublist.insert(0, sublist[0])  # Duplicate the first item
                sublist.append(sublist[-1])  # Duplicate the last item

        # Add back the removed sublists at their original indexes
        for idx, sublist in removed_sublists.items():
            if idx < len(remaining_notes):
                remaining_notes.insert(idx, sublist)
            else:
                remaining_notes.append(sublist)  # Add at the end if index is out of range

        # Final modified list
        (remaining_notes)


        music_data = remaining_notes

        # Calculate the sum of durations for each position in the sublists
        def sum_durations(data):
            sums = [0.0, 0.0, 0.0, 0.0]  # Initialize sums for 4 positions
            for sublist in data:
                for i, item in enumerate(sublist):
                    parts = item.split()
                    if len(parts) == 2:  # Ensure there are both note and duration parts
                        try:
                            duration = float(parts[1])
                            sums[i] += duration
                        except ValueError:
                            pass  # Skip items that cannot be converted to float
            return sums

        duration_sums = sum_durations(music_data)

        # Main list from which to retrieve sublists
        main_list = remaining_notes
        # Indexes specifying sublist arrangements
        indexes = result_indices

        # Retrieve sublists
        sublists = [[main_list[i] for i in sublist] for sublist in indexes]

        # Print the result
        (sublists)


        news = []
        # Original list of musical notes
        for data in sublists:
            # Process the first sublist to find maximum duration and their positions
            first_sublist = data[0]
            # Extract durations as floats
            durations = [float(note.split()[1]) for note in first_sublist]
            # Find the maximum duration
            max_duration = max(durations)
            # Find all positions with the maximum duration
            max_positions = [index for index, duration in enumerate(durations) if duration == max_duration]

            # Number of positions based on the first sublist
            num_positions = len(first_sublist)

            # Initialize the new data with the first sublist unchanged
            new_data = [first_sublist]

            # Process each subsequent sublist
            for sublist in data[1:]:
                # Initialize a new sublist with '-' placeholders
                new_sublist = ['-'] * num_positions
                # Iterator for the current sublist's elements
                sublist_iter = iter(sublist)
                # Fill in the non-max positions with actual notes
                for i in range(num_positions):
                    if i not in max_positions:
                        try:
                            new_sublist[i] = next(sublist_iter)
                        except StopIteration:
                            # If there are fewer elements, keep '-'
                            new_sublist[i] = '-'
                # Append the transformed sublist to the new data
                new_data.append(new_sublist)

            # Print the transformed list
            news.append(new_data)

        nested_list = news
        indexes = result_indices

        # Flattening the nested list
        flattened_list = [item for sublist in nested_list for item in sublist]
        flattened_index = [item for sublist in indexes for item in sublist]

        (flattened_index)

        # Define the main list
        main_list = remaining_notes
        # The sublist to be inserted into the main list
        sublist_to_insert = flattened_list

        # List of indexes to replace
        indexes_to_replace = flattened_index

        # Replace the sublists in the main list at the specified indexes
        for idx, sublist in zip(indexes_to_replace, sublist_to_insert):
            main_list[idx] = sublist


        # Given list of notes with their durations
        music_notes = main_list
        # Initialize sums for each column
        sum_first = 0
        sum_second = 0
        sum_third = 0
        sum_fourth = 0

        # Iterate over each sublist
        for sublist in music_notes:
            # Process each note and duration
            for i, note in enumerate(sublist):
                if note != '-':
                    note, duration = note.split()
                    duration = float(duration)  # Convert duration to float
                    if i == 0:
                        sum_first += duration
                    elif i == 1:
                        sum_second += duration
                    elif i == 2:
                        sum_third += duration
                    elif i == 3:
                        sum_fourth += duration

        data = main_list

        # Remove empty sublists
        filtered_data = [sublist for sublist in data if sublist]

        # Original list
        data = filtered_data

        # Original list of musical notes
        notes = filtered_data



        # Original list
        data = filtered_data
        # Ensure all sublists have 4 members
        def ensure_four_members(data):
            updated_data = []
            for sublist in data:
                if len(sublist) == 1:
                    # Duplicate the single item three times
                    updated_data.append(sublist * 4)
                else:
                    # Keep the original sublist
                    updated_data.append(sublist)
            return updated_data

        # Update the list
        updated_data = ensure_four_members(data)




        notes = updated_data
        data = updated_data



        # Replace the flat sign '-' attached to notes but preserve standalone '-'
        updated_notes = [
            [
                note.replace('-', 'b') if '-' in note and note != '-' else note
                for note in row
            ]
            for row in notes
        ]

        # Group elements by position
        grouped = list(zip(*data))

        # Convert tuples to lists
        first_members = list(grouped[0])
        vis_1 = first_members
        second_members = list(grouped[1])
        vis_2 = second_members
        third_members = list(grouped[2])
        vis_3 = third_members
        fourth_members = list(grouped[3])
        vis_4 = fourth_members

        notes_mappings = {
            'C# major': {'C#': '1', 'C': '1.0', 'C-': '1.0', 'D': '2', 'D#': '2.0', 'D-': '2.0',
                        'E': '3', 'E#': '3.0', 'E-': '3.0', 'F': '4', 'F#': '4.0', 'F-': '4.0',
                        'G': '5', 'G#': '5.0', 'G-': '5.0', 'A': '6', 'A#': '6.0', 'A-': '6.0',
                        'B': '7', 'B#': '7.0', 'B-': '7.0'},
            'G major': {'G': '1', 'G#': '1.0', 'G-': '1.0', 'A': '2', 'A#': '2.0', 'A-': '2.0',
                        'B': '3', 'B#': '3.0', 'B-': '3.0', 'C': '4', 'C#': '4.0', 'C-': '4.0',
                        'D': '5', 'D#': '5.0', 'D-': '5.0', 'E': '6', 'E#': '6.0', 'E-': '6.0',
                        'F': '7', 'F#': '7.0', 'F-': '7.0'},
            'D minor': {'D': '1', 'D#': '1.0', 'D-': '1.0', 'E': '2', 'E#': '2.0', 'E-': '2.0',
                        'F': '3', 'F#': '3.0', 'F-': '3.0', 'G': '4', 'G#': '4.0', 'G-': '4.0',
                        'A': '5', 'A#': '5.0', 'A-': '5.0', 'B-': '6', 'B': '6.0', 'B#': '6.0',
                        'C': '7', 'C#': '7.0', 'C-': '7.0'},
            'G minor': {'G': '1', 'G#': '1.0', 'G-': '1.0', 'A': '2', 'A#': '2.0', 'A-': '2.0',
                        'B-': '3', 'B': '3.0', 'B#': '3.0', 'C': '4', 'C#': '4.0', 'C-': '4.0',
                        'D': '5', 'D#': '5.0', 'D-': '5.0', 'E-': '6', 'E': '6.0', 'E#': '6.0',
                        'F': '7', 'F#': '7.0', 'F-': '7.0'},
            'A minor': {'A': '1', 'A#': '1.0', 'A-': '1.0', 'B-': '2', 'B': '2.0', 'B#': '2.0',
                        'C': '3', 'C#': '3.0', 'C-': '3.0', 'D': '4', 'D#': '4.0', 'D-': '4.0',
                        'E': '5', 'E#': '5.0', 'E-': '5.0', 'F': '6', 'F#': '6.0', 'F-': '6.0',
                        'G': '7', 'G#': '7.0', 'G-': '7.0'},
            'C major': {'C': '1', 'C#': '1.0', 'C-': '1.0', 'D': '2', 'D#': '2.0', 'D-': '2.0',
                        'E': '3', 'E#': '3.0', 'E-': '3.0', 'F': '4', 'F#': '4.0', 'F-': '4.0',
                        'G': '5', 'G#': '5.0', 'G-': '5.0', 'A': '6', 'A#': '6.0', 'A-': '6.0',
                        'B': '7', 'B#': '7.0', 'B-': '7.0'},
            'D major': {'D': '1', 'D#': '1.0', 'D-': '1.0', 'E': '2', 'E#': '2.0', 'E-': '2.0',
                        'F#': '3', 'F': '3.0', 'F-': '3.0', 'G': '4', 'G#': '4.0', 'G-': '4.0',
                        'A': '5', 'A#': '5.0', 'A-': '5.0', 'B': '6', 'B#': '6.0', 'B-': '6.0',
                        'C#': '7', 'C': '7.0', 'C-': '7.0'},
            'E major': {'E': '1', 'E#': '1.0', 'E-': '1.0', 'F#': '2', 'F': '2.0', 'F-': '2.0',
                        'G#': '3', 'G': '3.0', 'G-': '3.0', 'A': '4', 'A#': '4.0', 'A-': '4.0',
                        'B': '5', 'B#': '5.0', 'B-': '5.0', 'C#': '6', 'C': '6.0', 'C-': '6.0',
                        'D#': '7', 'D': '7.0', 'D-': '7.0'},
            'F minor': {'F': '1', 'F#': '1.0', 'F-': '1.0', 'G': '2', 'G#': '2.0', 'G-': '2.0',
                        'A-': '3', 'A': '3.0', 'A#': '3.0', 'B-': '4', 'B': '4.0', 'B#': '4.0',
                        'C': '5', 'C#': '5.0', 'C-': '5.0', 'D': '6', 'D#': '6.0', 'D-': '6.0',
                        'E-': '7', 'E': '7.0', 'E#': '7.0'},
            'E- major': {'E-': '1', 'E': '1.0', 'E#': '1.0', 'F': '2', 'F#': '2.0', 'F-': '2.0',
                        'G': '3', 'G#': '3.0', 'G-': '3.0', 'A-': '4', 'A': '4.0', 'A#': '4.0',
                        'B-': '5', 'B': '5.0', 'B#': '5.0', 'C': '6', 'C#': '6.0', 'C-': '6.0',
                        'D': '7', 'D#': '7.0', 'D-': '7.0'},
            'C minor': {'C': '1', 'C#': '1.0', 'C-': '1.0', 'D': '2', 'D#': '2.0', 'D-': '2.0',
                        'E-': '3', 'E': '3.0', 'E#': '3.0', 'F': '4', 'F#': '4.0', 'F-': '4.0',
                        'G': '5', 'G#': '5.0', 'G-': '5.0', 'A-': '6', 'A': '6.0', 'A#': '6.0',
                        'B-': '7', 'B': '7.0', 'B#': '7.0'},
            'B- minor': {'B-': '1', 'B': '1.0', 'B#': '1.0', 'C': '2', 'C#': '2.0', 'C-': '2.0',
                        'D-': '3', 'D': '3.0', 'D#': '3.0', 'E-': '4', 'E': '4.0', 'E#': '4.0',
                        'F': '5', 'F#': '5.0', 'F-': '5.0', 'G': '6', 'G#': '6.0', 'G-': '6.0',
                        'A-': '7', 'A': '7.0', 'A#': '7.0'},
            'B minor': {'B': '1', 'B#': '1.0', 'B-': '1.0', 'C': '2', 'C#': '2.0', 'C-': '2.0',
                        'D': '3', 'D#': '3.0', 'D-': '3.0', 'E': '4', 'E#': '4.0', 'E-': '4.0',
                        'F#': '5', 'F': '5.0', 'F-': '5.0', 'G': '6', 'G#': '6.0', 'G-': '6.0',
                        'A': '7', 'A#': '7.0', 'A-': '7.0'},
            'A- major': {'A-': '1', 'A': '1.0', 'A#': '1.0', 'B-': '2', 'B': '2.0', 'B#': '2.0',
                        'C': '3', 'C#': '3.0', 'C-': '3.0', 'D-': '4', 'D': '4.0', 'D#': '4.0',
                        'E-': '5', 'E': '5.0', 'E#': '5.0', 'F': '6', 'F#': '6.0', 'F-': '6.0',
                        'G': '7', 'G#': '7.0', 'G-': '7.0'},
            'A major': {'A': '1', 'A#': '1.0', 'A-': '1.0', 'B': '2', 'B-': '2.0', 'B#': '2.0',
                        'C#': '3', 'C': '3.0', 'C#': '3.0', 'D': '4', 'D#': '4.0', 'D-': '4.0',
                        'E': '5', 'E-': '5.0', 'E#': '5.0', 'F#': '6', 'F': '6.0', 'F-': '6.0',
                        'G#': '7', 'G': '7.0', 'G-': '7.0'},
            'F major': {'F': '1', 'F#': '1.0', 'F-': '1.0', 'G': '2', 'G#': '2.0', 'G-': '2.0',
                        'A': '3', 'A#': '3.0', 'A-': '3.0', 'B-': '4', 'B': '4.0', 'B#': '4.0',
                        'C': '5', 'C#': '5.0', 'C-': '5.0', 'D': '6', 'D#': '6.0', 'D-': '6.0',
                        'E': '7', 'E-': '7.0', 'E#': '7.0'},
            'B- major': {'B-': '1', 'B': '1.0', 'B#': '1.0', 'C': '2', 'C#': '2.0', 'C-': '2.0',
                        'D': '3', 'D#': '3.0', 'D-': '3.0', 'E-': '4', 'E': '4.0', 'E#': '4.0',
                        'F': '5', 'F#': '5.0', 'F-': '5.0', 'G': '6', 'G#': '6.0', 'G-': '6.0',
                        'A-': '7', 'A': '7.0', 'A#': '7.0'},
            'E minor': {'E': '1', 'E-': '1.0', 'F': '2', 'F#': '2.0', 'F-': '2.0', 'G': '3',
                        'G#': '3.0', 'G-': '3.0', 'A': '4', 'A#': '4.0', 'A-': '4.0', 'B-': '5',
                        'B': '5.0', 'B#': '5.0', 'C': '6', 'C#': '6.0', 'C-': '6.0', 'D': '7',
                        'D#': '7.0', 'D-': '7.0'}
        }

        # List of notes with durations
        # notes_list = third_members

        # Mapping for the major key used (change this as needed)
        key = str(key_signature)


        # Input string
        input_string = key

        # Capitalize the first letter
        capitalized_string = input_string.capitalize()

        # Print the result
        key = capitalized_string

        # for the visuas
        # Replace notes with mapped values
        def replace_notes_with_mapping(notes_list, key):
            mapped_notes = notes_mappings[key]
            replaced_list = []

            for note in notes_list:
                if note == '-':
                    replaced_list.append('-')  # Append '-' without removal
                else:
                    note_name, duration = note.split(' ')
                    # Remove the octave number from the note name
                    base_note = ''.join([char for char in note_name if not char.isdigit()])
                    if base_note in mapped_notes:
                        mapped_note = mapped_notes[base_note]
                        replaced_list.append(f'{mapped_note} {duration}')
                    else:
                        replaced_list.append(note)  # If the note is not found in the map

            return replaced_list

        # Replace the notes in the list with new variable names
        updated_notes_list_1 = replace_notes_with_mapping(first_members, key)
        updated_notes_list_2 = replace_notes_with_mapping(second_members, key)
        updated_notes_list_3 = replace_notes_with_mapping(third_members, key)
        updated_notes_list_4 = replace_notes_with_mapping(fourth_members, key)



        # Replace notes with mapped values
        def replace_notes_with_mapping(notes_list, key):
            mapped_notes = notes_mappings[key]
            replaced_list = []

            for note in notes_list:
                if note == '-':
                    replaced_list.append('-')
                else:
                    note_name, duration = note.split(' ')
                    # Remove the octave number from the note name
                    base_note = ''.join([char for char in note_name if not char.isdigit()])
                    if base_note in mapped_notes:
                        mapped_note = mapped_notes[base_note]
                        replaced_list.append(f'{mapped_note} {duration}')
                    else:
                        replaced_list.append(note)  # If the note is not found in the map

            return replaced_list

        # Replace the notes in the list
        replaced_notes_list_1 = replace_notes_with_mapping(first_members, key)
        replaced_notes_list_2 = replace_notes_with_mapping(second_members, key)
        replaced_notes_list_3 = replace_notes_with_mapping(third_members, key)
        replaced_notes_list_4 = replace_notes_with_mapping(fourth_members, key)

        # Output the replaced notes list

        #  Function to process the lists
        def process_notes(notes_list):
            return [
                note.replace('-', 'b') if '-' in note else note
                for note in notes_list if note != '-'
            ]

        # Apply the function to each list
        first_members = process_notes(first_members)
        second_members = process_notes(second_members)
        third_members = process_notes(third_members)
        fourth_members = process_notes(fourth_members)

        def process_replaced_notes_list(note_list):
            processed_list = []
            for item in note_list:
                if '-' in item:
                    processed_list.append('-')  # Append the '-' directly without processing
                else:
                    # Split the string into components
                    parts = item.split()
                    # Convert the first part to an integer and keep the second part as float
                    sublist = [int(float(parts [0])), float(parts[1])]
                    processed_list.append(sublist)
            return processed_list

        # Process each list
        updated_notes_list_1 = process_replaced_notes_list(updated_notes_list_1)
        updated_notes_list_2 = process_replaced_notes_list(updated_notes_list_2)
        updated_notes_list_3 = process_replaced_notes_list(updated_notes_list_3)
        updated_notes_list_4 = process_replaced_notes_list(updated_notes_list_4)


        # Function to convert list items and group them into sublists
        def process_replaced_notes_list(note_list):
            processed_list = []
            for item in note_list:
                if '-' in item:
                    continue  # Skip items with '-'
                # Split the string into components
                parts = item.split()
                # Convert the first part to an integer and keep the second part as float
                sublist = [int(float(parts[0])), float(parts[1])]
                processed_list.append(sublist)
            return processed_list

        # Process each list
        replaced_notes_list_1 = process_replaced_notes_list(replaced_notes_list_1)
        replaced_notes_list_2 = process_replaced_notes_list(replaced_notes_list_2)
        replaced_notes_list_3 = process_replaced_notes_list(replaced_notes_list_3)
        replaced_notes_list_4 = process_replaced_notes_list(replaced_notes_list_4)

        def process_music_notes(music_notes):
            octaves = []

            # Extract octaves, skipping '-'
            for item in music_notes:
                if '-' in item:
                    continue
                note, _ = item.split()
                octave = int(note[-1])
                octaves.append(octave)

            # Find the modal octave
            modal_octave = Counter(octaves).most_common(1)[0][0]

            # Compare each item's octave to the modal value
            result = []
            for item in music_notes:
                if '-' in item:
                    result.append('-')
                else:
                    note, _ = item.split()
                    octave = int(note[-1])
                    if octave == modal_octave:
                        result.append(7)
                    elif octave == modal_octave - 1:
                        result.append(14)
                    elif octave == modal_octave + 1:
                        result.append(0)

            return result

        # Process each list
        first_members_processed = process_music_notes(first_members)
        vis_pro_1 = process_music_notes(vis_1)
        second_members_processed = process_music_notes(second_members)
        vis_pro_2 = process_music_notes(vis_2)
        third_members_processed = process_music_notes(third_members)
        vis_pro_3 = process_music_notes(vis_3)
        fourth_members_processed = process_music_notes(fourth_members)
        vis_pro_4 = process_music_notes(vis_4)




        def add_to_first_items(replaced_notes, processed_members):
            result = []
            for note, addition in zip(replaced_notes, processed_members):
                if addition == '-':
                    result.append('-')
                else:
                    sum_value = note[0] + addition
                    result.append([sum_value, note[1]])
            return result

        # Process each list
        cc = replaced_notes_list_1
        cd = first_members_processed
        replaced_notes_list_1_processed = add_to_first_items(replaced_notes_list_1, first_members_processed)
        replaced_notes_list_2_processed = add_to_first_items(replaced_notes_list_2, second_members_processed)
        replaced_notes_list_3_processed = add_to_first_items(replaced_notes_list_3, third_members_processed)
        replaced_notes_list_4_processed = add_to_first_items(replaced_notes_list_4, fourth_members_processed)


        # for visuals
        replaced_notes_list_1_processed_ = add_to_first_items(updated_notes_list_1, vis_pro_1)
        replaced_notes_list_2_processed_ = add_to_first_items(updated_notes_list_2, vis_pro_2)
        replaced_notes_list_3_processed_ = add_to_first_items(updated_notes_list_3, vis_pro_3)
        replaced_notes_list_4_processed_ = add_to_first_items(updated_notes_list_4, vis_pro_4)

        data = replaced_notes_list_1_processed
        total_duration = sum(sublist[1] for sublist in data)



        # Assuming the input lists are provided
        input_lists = [
            replaced_notes_list_1_processed_,
            replaced_notes_list_2_processed_,
            replaced_notes_list_3_processed_,
            replaced_notes_list_4_processed_
        ]

        music_mapping = {
            'd,': 1, 'de': 1.0,
            'r,': 2, 're': 2.0,
            'm,': 3, 'ma': 3.0,
            'f,': 4, 'fe': 4.0,
            's,': 5, 'se': 5.0,
            'l,': 6, 'la': 6.0,
            't,': 7, 'ta': 7.0,
            'd': 8, 'de': 8.0,
            'r': 9, 're': 9.0,
            'm': 10, 'ma': 10.0,
            'f': 11, 'fe': 11.0,
            's': 12, 'se': 12.0,
            'l': 13, 'la': 13.0,
            't': 14, 'ta': 14.0,
            "d*": 15, 'de*': 15.0,
            'r*': 16, 're*': 16.0,
            'm*': 17, 'ma*': 17.0,
            'f*': 18, 'fe*': 18.0,
            's*': 19, 'se*': 19.0,
            'l*': 20, 'la*': 20.0,
            't*': 21, 'ta*': 21.0,
        }

        # Reverse the mapping to get numbers as keys and notes as values
        reverse_mapping = {v: k for k, v in music_mapping.items()}

        # Function to transform each list
        def transform_list(input_list):
            return [
                [reverse_mapping.get(sublist[0], sublist[0]), sublist[1]] if sublist[0] != '-' else sublist
                for sublist in input_list
            ]

        # Apply the transformation to each list
        output_lists = [transform_list(input_list) for input_list in input_lists]


        # Function to remove float items and flatten the list
        def flatten_note_list(note_list):
            return [item[0] for item in note_list]

        # Process each note list
        flat_list_1 = flatten_note_list(output_lists[0])
        flat_list_2 = flatten_note_list(output_lists[1])
        flat_list_3 = flatten_note_list(output_lists[2])
        flat_list_4 = flatten_note_list(output_lists[3])


        # List of sublists with music notes, octaves, and durations
        music_notes = updated_data
        # Function to extract duration and return the minimum for each sublist
        def get_least_durations(music_notes):
            durations = []

            for sublist in music_notes:
                # Filter out invalid entries (e.g., '-')
                valid_durations = [float(note.split()[-1]) for note in sublist if note != '-']
                if valid_durations:
                    # Append the minimum duration of the sublist
                    durations.append(min(valid_durations))

            return durations

        # Get the least durations for each sublist
        least_durations = get_least_durations(music_notes)
        visual_treble = flat_list_1
        visual_alto = flat_list_2
        visual_tenor = flat_list_3
        visual_bass = flat_list_4
        sn = range(1,100)

        rows = zip( sn, visual_treble, visual_alto, visual_tenor, visual_bass, least_durations)


        return render(request, 'musicdisplay.html', {"tune_title":tune_title, "music_key":music_keyy, "hymn_verse": hymn_verse,"rows": rows, "durations": least_durations, 'treble_notes': first_members, 'alto_notes': second_members, 'tenor_notes': third_members, 'bass_notes': fourth_members})
    except Exception as e:
    # Log the exception if necessary
        return redirect('/sorry/')



def custom_sitemap_view(request, sitemaps, **kwargs):
    response = sitemap(request, sitemaps, **kwargs)
    # Explicitly allow indexing for the sitemap
    response['X-Robots-Tag'] = 'all'
    return response


def robots_txt(request):
    content = """User-agent: *
    Disallow:
    Sitemap: https://fullchoir.com/sitemap.xml
    """
    return HttpResponse(content, content_type="text/plain")

# # analyzer/views.py
# import librosa
# import tempfile

# from .forms import AudioAnalysisForm, AmapianoAnalysisForm

# def process_audio(uploaded_file, csv_filename):
#     """Shared audio processing logic"""
#     with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
#         for chunk in uploaded_file.chunks():
#             tmp_file.write(chunk)
#         tmp_path = tmp_file.name

#     try:
#         # Audio processing
#         y, sr = librosa.load(tmp_path, sr=44100)

#         # Generate time axis in ms
#         duration_sec = len(y) / sr
#         time_ms = np.arange(0, duration_sec * 1000, 1)
#         time_sec = time_ms / 1000.0

#         # Interpolate amplitudes
#         orig_times = np.arange(len(y)) / sr
#         amplitude_ms = np.interp(time_sec, orig_times, y)

#         # Create DataFrame
#         df = pd.DataFrame({
#             "time_ms": time_ms,
#             "amplitude": amplitude_ms
#         })

#         # CSV response
#         response = HttpResponse(content_type='text/csv')
#         response['Content-Disposition'] = f'attachment; filename="{csv_filename}.csv"'
#         df.to_csv(response, index=False)
#         return response

#     finally:
#         os.unlink(tmp_path)

# def amapiano(request):
#     if request.method == 'POST':
#         form = AmapianoAnalysisForm(request.POST, request.FILES)
#         if form.is_valid():
#             try:
#                 return process_audio(
#                     request.FILES['audio_file'],
#                     form.cleaned_data['csv_filename']
#                 )
#             except Exception as e:
#                 return render(request, 'error.html', {
#                     'error': f"Amapiano processing failed: {str(e)}",
#                     'form': form
#                 })

#     form = AmapianoAnalysisForm()
#     return render(request, 'amapiano.html', {'form': form})




# # analyzer/views.py
# import numpy as np
# import pandas as pd
# from scipy import signal
# import tempfile
# import time
# from django.shortcuts import render
# from .forms import CSVAmapianoForm

# def csvamapiano(request):
#     context = {'form': CSVAmapianoForm()}

#     if request.method == 'POST':
#         form = CSVAmapianoForm(request.POST, request.FILES)
#         context['form'] = form

#         if form.is_valid():
#             try:
#                 start_time = time.time()

#                 # Process short file
#                 short_df = pd.read_csv(request.FILES['short_file'], header=None, names=['time_ms', 'amplitude'])
#                 short_df = short_df.apply(pd.to_numeric, errors='coerce').dropna()
#                 short_time, short_amp = short_df['time_ms'].values, short_df['amplitude'].values

#                 # Process long file
#                 long_df = pd.read_csv(request.FILES['long_file'], header=None, names=['time_ms', 'amplitude'])
#                 long_df = long_df.apply(pd.to_numeric, errors='coerce').dropna()
#                 long_time, long_amp = long_df['time_ms'].values, long_df['amplitude'].values

#                 if len(short_amp) > len(long_amp):
#                     raise ValueError("Short file is longer than long file - please check your inputs")

#                 # Find the match
#                 window_size = len(short_amp)
#                 short_norm = (short_amp - np.mean(short_amp)) / (np.std(short_amp) + 1e-10)
#                 long_norm = (long_amp - np.mean(long_amp)) / (np.std(long_amp) + 1e-10)
#                 correlation = signal.correlate(long_norm, short_norm, mode='valid')
#                 best_pos = np.argmax(correlation)

#                 context.update({
#                     'results': {
#                         'short_start': short_time[0],
#                         'short_end': short_time[-1],
#                         'long_start': long_time[best_pos],
#                         'long_end': long_time[min(best_pos + window_size - 1, len(long_time)-1)],
#                         'correlation': correlation[best_pos],
#                         'processing_time': time.time() - start_time,
#                         'short_file_name': request.FILES['short_file'].name,
#                         'long_file_name': request.FILES['long_file'].name,
#                     },
#                     'show_results': True
#                 })



#             except Exception as e:
#                 context['error'] = str(e)

#     return render(request, 'csvamapiano.html', context)


























# analyzer/views.py
import librosa
import tempfile
import numpy as np
import os
from django.http import HttpResponse
from django.shortcuts import render
import pandas as pd

from .forms import AudioAnalysisForm, AmapianoAnalysisForm

def process_audio(uploaded_file, output_filename):
    """Shared audio processing logic - now outputs to TXT"""
    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
        for chunk in uploaded_file.chunks():
            tmp_file.write(chunk)
        tmp_path = tmp_file.name

    try:
        # Audio processing
        y, sr = librosa.load(tmp_path, sr=44100)

        # Generate time axis in ms
        duration_sec = len(y) / sr
        time_ms = np.arange(0, duration_sec * 1000, 1)
        time_sec = time_ms / 1000.0

        # Interpolate amplitudes
        orig_times = np.arange(len(y)) / sr
        amplitude_ms = np.interp(time_sec, orig_times, y)

        # Create response with space-efficient TXT format
        response = HttpResponse(content_type='text/plain')
        response['Content-Disposition'] = f'attachment; filename="{output_filename}.txt"'

        # Write data in compact format: time_ms,amplitude (one decimal place)
        lines = []
        for t, amp in zip(time_ms, amplitude_ms):
            lines.append(f"{int(t)},{amp:.1f}")

        response.write("\n".join(lines))
        return response

    finally:
        os.unlink(tmp_path)

def amapiano(request):
    if request.method == 'POST':
        form = AmapianoAnalysisForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                return process_audio(
                    request.FILES['audio_file'],
                    form.cleaned_data['csv_filename']  # Note: might want to rename this field
                )
            except Exception as e:
                return render(request, 'error.html', {
                    'error': f"Amapiano processing failed: {str(e)}",
                    'form': form
                })

    form = AmapianoAnalysisForm()
    return render(request, 'amapiano.html', {'form': form})








# import numpy as np
# from scipy import signal
# import tempfile
# import time
# from django.shortcuts import render
# from .forms import CSVAmapianoForm

# def ms_to_min_sec(ms):
#     """Convert milliseconds to minutes:seconds format"""
#     seconds = ms / 1000
#     minutes = int(seconds // 60)
#     seconds = seconds % 60
#     return f"{minutes}:{seconds:06.3f}"

# def parse_txt_file(file):
#     """Parse TXT file with time,amplitude data"""
#     time_ms = []
#     amplitude = []
#     for line in file:
#         line = line.decode('utf-8').strip()
#         if line:
#             try:
#                 t, amp = line.split(',')
#                 time_ms.append(float(t))
#                 amplitude.append(float(amp))
#             except ValueError:
#                 continue
#     return np.array(time_ms), np.array(amplitude)

# def txtamapiano(request):
#     context = {'form': CSVAmapianoForm()}  # Note: Consider renaming this to TXTAmapianoForm

#     if request.method == 'POST':
#         form = CSVAmapianoForm(request.POST, request.FILES)
#         context['form'] = form

#         if form.is_valid():
#             try:
#                 start_time = time.time()

#                 # Process short file
#                 short_time, short_amp = parse_txt_file(request.FILES['short_file'])

#                 # Process long file
#                 long_time, long_amp = parse_txt_file(request.FILES['long_file'])

#                 if len(short_amp) > len(long_amp):
#                     raise ValueError("Short file is longer than long file - please check your inputs")

#                 # Find the match
#                 window_size = len(short_amp)
#                 short_norm = (short_amp - np.mean(short_amp)) / (np.std(short_amp) + 1e-10)
#                 long_norm = (long_amp - np.mean(long_amp)) / (np.std(long_amp) + 1e-10)
#                 correlation = signal.correlate(long_norm, short_norm, mode='valid')
#                 best_pos = np.argmax(correlation)

#                 context.update({
#                     'results': {
#                         'short_start': ms_to_min_sec(short_time[0]),
#                         'short_end': ms_to_min_sec(short_time[-1]),
#                         'long_start': ms_to_min_sec(long_time[best_pos]),
#                         'long_end': ms_to_min_sec(long_time[min(best_pos + window_size - 1, len(long_time)-1)]),
#                         'correlation': correlation[best_pos],
#                         'processing_time': time.time() - start_time,
#                         'short_file_name': request.FILES['short_file'].name,
#                         'long_file_name': request.FILES['long_file'].name,
#                     },
#                     'show_results': True
#                 })

#             except Exception as e:
#                 context['error'] = str(e)

#     return render(request, 'csvamapiano.html', context)  # Note: Consider renaming template to txtamapiano.html













# from django.shortcuts import render
# from django.http import HttpResponse
# import numpy as np
# from scipy import signal
# import time
# from .forms import TXTAmapianoForm  # You'll need to create this form

# def ms_to_min_sec(ms):
#     """Convert milliseconds to minutes:seconds.milliseconds format"""
#     seconds = ms / 1000
#     minutes = int(seconds // 60)
#     seconds = seconds % 60
#     return f"{minutes}:{seconds:06.3f}"

# def parse_txt_file(file):
#     """Parse uploaded TXT file"""
#     time_ms = []
#     amplitude = []
#     for line in file:
#         line = line.decode('utf-8').strip()
#         if line:
#             try:
#                 t, amp = line.split(',')
#                 time_ms.append(float(t))
#                 amplitude.append(float(amp))
#             except ValueError:
#                 continue
#     return np.array(time_ms), np.array(amplitude)

# def find_top_matches(short_amp, long_amp, long_time, top_n=3):
#     """Find top N matches with highest correlation scores"""
#     short_norm = (short_amp - np.mean(short_amp)) / (np.std(short_amp) + 1e-10)
#     long_norm = (long_amp - np.mean(long_amp)) / (np.std(long_amp) + 1e-10)
#     correlation = signal.correlate(long_norm, short_norm, mode='valid')
#     window_size = len(short_amp)

#     available_matches = len(correlation)
#     top_n = min(top_n, available_matches)

#     if top_n <= 0:
#         return []

#     top_indices = np.argpartition(correlation, -top_n)[-top_n:]
#     top_indices = top_indices[np.argsort(correlation[top_indices])[::-1]]

#     results = []
#     for pos in top_indices:
#         start_ms = long_time[pos]
#         end_ms = long_time[min(pos + window_size - 1, len(long_time)-1)]
#         results.append({
#             'start': ms_to_min_sec(start_ms),
#             'end': ms_to_min_sec(end_ms),
#             'correlation': float(correlation[pos])  # Convert numpy float to Python float
#         })
#     return results

# def txtamapiano(request):
#     context = {'form': TXTAmapianoForm()}

#     if request.method == 'POST':
#         form = TXTAmapianoForm(request.POST, request.FILES)
#         context['form'] = form

#         if form.is_valid():
#             try:
#                 start_time = time.time()

#                 # Process files
#                 short_time, short_amp = parse_txt_file(request.FILES['short_file'])
#                 long_time, long_amp = parse_txt_file(request.FILES['long_file'])

#                 # Validate
#                 if len(short_amp) > len(long_amp):
#                     raise ValueError("Short file is longer than long file!")
#                 if len(short_amp) == 0 or len(long_amp) == 0:
#                     raise ValueError("One or both files are empty!")

#                 # Find matches
#                 top_matches = find_top_matches(short_amp, long_amp, long_time)

#                 context.update({
#                     'results': {
#                         'top_matches': top_matches,
#                         'processing_time': round(time.time() - start_time, 2),
#                         'short_file_name': request.FILES['short_file'].name,
#                         'long_file_name': request.FILES['long_file'].name,
#                     },
#                     'show_results': True
#                 })

#             except Exception as e:
#                 context['error'] = str(e)

#     return render(request, 'csvamapiano.html', context)











# from django.shortcuts import render
# from django.core.files.storage import FileSystemStorage
# import os
# import numpy as np
# from scipy import signal
# import time

# def ms_to_min_sec(ms):
#     """Convert milliseconds to minutes:seconds.milliseconds format"""
#     seconds = ms / 1000
#     minutes = int(seconds // 60)
#     seconds = seconds % 60
#     return f"{minutes}:{seconds:06.3f}"

# def parse_txt_file(file_path):
#     """Parse TXT file with auto-detection of format (comma or tab separated)"""
#     time_ms = []
#     amplitude = []

#     with open(file_path, 'r') as file:
#         for line in file:
#             line = line.strip()

#             # Skip empty lines and comment lines
#             if not line or line.startswith('#'):
#                 continue

#             # Determine separator (comma or tab)
#             if ',' in line:
#                 separator = ','
#             elif '\t' in line:
#                 separator = '\t'
#             else:
#                 continue  # Skip lines with unknown format

#             try:
#                 t, amp = line.split(separator)
#                 time_ms.append(float(t))
#                 amplitude.append(float(amp))
#             except ValueError:
#                 continue  # Skip malformed lines

#     return np.array(time_ms), np.array(amplitude)

# def find_top_matches(short_amp, long_amp, long_time, top_n=3, min_separation_ms=1000):
#     """Find top N non-overlapping matches with highest correlation scores"""
#     short_norm = (short_amp - np.mean(short_amp)) / (np.std(short_amp) + 1e-10)
#     long_norm = (long_amp - np.mean(long_amp)) / (np.std(long_amp) + 1e-10)
#     correlation = signal.correlate(long_norm, short_norm, mode='valid')
#     window_size = len(short_amp)

#     available_matches = len(correlation)
#     if available_matches == 0:
#         return []

#     # Get all possible matches sorted by correlation score
#     all_indices = np.argsort(correlation)[::-1]
#     all_matches = []
#     for pos in all_indices:
#         start_ms = long_time[pos]
#         end_ms = long_time[min(pos + window_size - 1, len(long_time)-1)]
#         all_matches.append({
#             'pos': pos,
#             'start_ms': start_ms,
#             'end_ms': end_ms,
#             'correlation': float(correlation[pos])
#         })

#     # Select mutually exclusive matches
#     selected_matches = []
#     used_positions = set()

#     for match in all_matches:
#         # Check if current match overlaps with any selected match
#         overlap = False
#         for selected in selected_matches:
#             if (match['start_ms'] <= selected['end_ms'] + min_separation_ms and
#                 match['end_ms'] >= selected['start_ms'] - min_separation_ms):
#                 overlap = True
#                 break

#         if not overlap:
#             selected_matches.append(match)
#             used_positions.add(match['pos'])
#             if len(selected_matches) >= top_n:
#                 break

#     # Format results
#     results = []
#     for match in selected_matches:
#         results.append({
#             'start': ms_to_min_sec(match['start_ms']),
#             'end': ms_to_min_sec(match['end_ms']),
#             'correlation': match['correlation']
#         })

#     return results

# def find_audio_matches(short_audio_path, long_audio_path):
#     """Main function to find matches between two audio files"""
#     start_time = time.time()
#     results = {}

#     try:
#         # Process files with new format-aware parser
#         short_time, short_amp = parse_txt_file(short_audio_path)
#         long_time, long_amp = parse_txt_file(long_audio_path)

#         # Enhanced validation
#         if len(short_amp) == 0:
#             raise ValueError("Short audio file is empty or malformed")
#         if len(long_amp) == 0:
#             raise ValueError("Long audio file is empty or malformed")
#         if len(short_amp) > len(long_amp):
#             raise ValueError(f"Short audio has more samples ({len(short_amp)}) than long audio ({len(long_amp)})")

#         # Find matches
#         top_matches = find_top_matches(short_amp, long_amp, long_time)

#         results = {
#             'top_matches': top_matches,
#             'processing_time': round(time.time() - start_time, 2),
#             'short_file_name': os.path.basename(short_audio_path),
#             'long_file_name': os.path.basename(long_audio_path),
#             'short_samples': len(short_amp),
#             'long_samples': len(long_amp),
#             'error': None
#         }

#     except Exception as e:
#         results = {
#             'error': str(e),
#             'top_matches': [],
#             'processing_time': 0,
#             'short_file_name': os.path.basename(short_audio_path),
#             'long_file_name': os.path.basename(long_audio_path),
#             'short_samples': 0,
#             'long_samples': 0
#         }

#     return results

# def txtamapiano(request):
#     context = {}

#     if request.method == 'POST' and request.FILES.get('short_audio') and request.FILES.get('long_audio'):
#         # Save uploaded files
#         fs = FileSystemStorage()
#         short_audio = request.FILES['short_audio']
#         long_audio = request.FILES['long_audio']

#         short_name = fs.save(short_audio.name, short_audio)
#         long_name = fs.save(long_audio.name, long_audio)

#         short_path = os.path.join(fs.location, short_name)
#         long_path = os.path.join(fs.location, long_name)

#         # Process the files
#         results = find_audio_matches(short_path, long_path)

#         # Clean up - remove uploaded files after processing
#         fs.delete(short_name)
#         fs.delete(long_name)

#         context['results'] = results

#     return render(request, 'csvamapiano.html', context)













# from django.shortcuts import render
# from django.core.files.storage import FileSystemStorage
# import os
# import numpy as np
# from scipy import signal
# import time
# from glob import glob

# def ms_to_min_sec(ms):
#     """Convert milliseconds to minutes:seconds.milliseconds format"""
#     seconds = ms / 1000
#     minutes = int(seconds // 60)
#     seconds = seconds % 60
#     return f"{minutes}:{seconds:06.3f}"

# def parse_txt_file(file_path):
#     """Parse TXT file with auto-detection of format (comma or tab separated)"""
#     time_ms = []
#     amplitude = []

#     with open(file_path, 'r') as file:
#         for line in file:
#             line = line.strip()

#             # Skip empty lines and comment lines
#             if not line or line.startswith('#'):
#                 continue

#             # Determine separator (comma or tab)
#             if ',' in line:
#                 separator = ','
#             elif '\t' in line:
#                 separator = '\t'
#             else:
#                 continue  # Skip lines with unknown format

#             try:
#                 t, amp = line.split(separator)
#                 time_ms.append(float(t))
#                 amplitude.append(float(amp))
#             except ValueError:
#                 continue  # Skip malformed lines

#     return np.array(time_ms), np.array(amplitude)

# def find_top_matches(short_amp, long_amp, long_time, top_n=3, min_separation_ms=1000):
#     """Find top N non-overlapping matches with highest correlation scores"""
#     short_norm = (short_amp - np.mean(short_amp)) / (np.std(short_amp) + 1e-10)
#     long_norm = (long_amp - np.mean(long_amp)) / (np.std(long_amp) + 1e-10)
#     correlation = signal.correlate(long_norm, short_norm, mode='valid')
#     window_size = len(short_amp)

#     available_matches = len(correlation)
#     if available_matches == 0:
#         return []

#     # Get all possible matches sorted by correlation score
#     all_indices = np.argsort(correlation)[::-1]
#     all_matches = []
#     for pos in all_indices:
#         start_ms = long_time[pos]
#         end_ms = long_time[min(pos + window_size - 1, len(long_time)-1)]
#         all_matches.append({
#             'pos': pos,
#             'start_ms': start_ms,
#             'end_ms': end_ms,
#             'correlation': float(correlation[pos])
#         })

#     # Select mutually exclusive matches
#     selected_matches = []
#     used_positions = set()

#     for match in all_matches:
#         # Check if current match overlaps with any selected match
#         overlap = False
#         for selected in selected_matches:
#             if (match['start_ms'] <= selected['end_ms'] + min_separation_ms and
#                 match['end_ms'] >= selected['start_ms'] - min_separation_ms):
#                 overlap = True
#                 break

#         if not overlap:
#             selected_matches.append(match)
#             used_positions.add(match['pos'])
#             if len(selected_matches) >= top_n:
#                 break

#     # Format results
#     results = []
#     for match in selected_matches:
#         results.append({
#             'start': ms_to_min_sec(match['start_ms']),
#             'end': ms_to_min_sec(match['end_ms']),
#             'correlation': match['correlation']
#         })


#     return results

# def txtamapiano(request):
#     context = {}
#     LONG_AUDIO_DIR = "/home/kofi532/asedachorale/adom/amapiano songs"

#     if request.method == 'POST' and request.FILES.get('short_audio'):
#         # Save uploaded file
#         fs = FileSystemStorage()
#         short_audio = request.FILES['short_audio']
#         short_name = fs.save(short_audio.name, short_audio)
#         short_path = os.path.join(fs.location, short_name)

#         try:
#             # Process short audio file
#             short_time, short_amp = parse_txt_file(short_path)

#             if len(short_amp) == 0:
#                 raise ValueError("Short audio file is empty or malformed")

#             # Get all TXT files in the long audio directory
#             long_files = glob(os.path.join(LONG_AUDIO_DIR, "*.txt"))

#             all_results = []
#             processing_start = time.time()

#             for long_file in long_files:
#                 try:
#                     long_time, long_amp = parse_txt_file(long_file)

#                     if len(long_amp) == 0:
#                         continue  # Skip empty files

#                     if len(short_amp) > len(long_amp):
#                         continue  # Skip files shorter than the sample

#                     # Find matches
#                     top_matches = find_top_matches(short_amp, long_amp, long_time)

#                     if top_matches:
#                         all_results.append({
#                             'file_name': os.path.basename(long_file),
#                             'matches': top_matches,
#                             'samples': len(long_amp)
#                         })

#                 except Exception as e:
#                     # Skip files that cause errors but continue with others
#                     continue

#             processing_time = round(time.time() - processing_start, 2)

#             context['results'] = {
#                 'short_file_name': short_audio.name,
#                 'short_samples': len(short_amp),
#                 'all_results': sorted(all_results, key=lambda x: max(m['correlation'] for m in x['matches']), reverse=True),
#                 'processing_time': processing_time,
#                 'files_processed': len(long_files),
#                 'files_matched': len(all_results),
#                 'error': None
#             }

#         except Exception as e:
#             context['results'] = {
#                 'error': str(e),
#                 'short_file_name': short_audio.name,
#                 'processing_time': 0,
#                 'files_processed': 0,
#                 'files_matched': 0
#             }

#         # Clean up - remove uploaded file
#         fs.delete(short_name)

#     return render(request, 'csvamapiano.html', context)





# from django.shortcuts import render
# from django.core.files.storage import FileSystemStorage
# import os
# import numpy as np
# from scipy import signal
# import time
# from glob import glob

# def ms_to_min_sec(ms):
#     """Convert milliseconds to minutes:seconds.milliseconds format"""
#     seconds = ms / 1000
#     minutes = int(seconds // 60)
#     seconds = seconds % 60
#     return f"{minutes}:{seconds:06.3f}"

# def parse_txt_file(file_path):
#     """Parse TXT file with auto-detection of format (comma or tab separated)"""
#     time_ms = []
#     amplitude = []

#     with open(file_path, 'r') as file:
#         for line in file:
#             line = line.strip()

#             # Skip empty lines and comment lines
#             if not line or line.startswith('#'):
#                 continue

#             # Determine separator (comma or tab)
#             if ',' in line:
#                 separator = ','
#             elif '\t' in line:
#                 separator = '\t'
#             else:
#                 continue  # Skip lines with unknown format

#             try:
#                 t, amp = line.split(separator)
#                 time_ms.append(float(t))
#                 amplitude.append(float(amp))
#             except ValueError:
#                 continue  # Skip malformed lines

#     return np.array(time_ms), np.array(amplitude)

# def find_top_matches(short_amp, long_amp, long_time, top_n=3, min_separation_ms=1000):
#     """Find top N non-overlapping matches with highest correlation scores"""
#     short_norm = (short_amp - np.mean(short_amp)) / (np.std(short_amp) + 1e-10)
#     long_norm = (long_amp - np.mean(long_amp)) / (np.std(long_amp) + 1e-10)
#     correlation = signal.correlate(long_norm, short_norm, mode='valid')
#     window_size = len(short_amp)

#     available_matches = len(correlation)
#     if available_matches == 0:
#         return []

#     # Get all possible matches sorted by correlation score
#     all_indices = np.argsort(correlation)[::-1]
#     all_matches = []
#     for pos in all_indices:
#         start_ms = long_time[pos]
#         end_ms = long_time[min(pos + window_size - 1, len(long_time)-1)]
#         all_matches.append({
#             'pos': pos,
#             'start_ms': start_ms,
#             'end_ms': end_ms,
#             'correlation': float(correlation[pos])
#         })

#     # Select mutually exclusive matches
#     selected_matches = []
#     used_positions = set()

#     for match in all_matches:
#         # Check if current match overlaps with any selected match
#         overlap = False
#         for selected in selected_matches:
#             if (match['start_ms'] <= selected['end_ms'] + min_separation_ms and
#                 match['end_ms'] >= selected['start_ms'] - min_separation_ms):
#                 overlap = True
#                 break

#         if not overlap:
#             selected_matches.append(match)
#             used_positions.add(match['pos'])
#             if len(selected_matches) >= top_n:
#                 break

#     # Format results
#     results = []
#     for match in selected_matches:
#         results.append({
#             'start': ms_to_min_sec(match['start_ms']),
#             'end': ms_to_min_sec(match['end_ms']),
#             'correlation': match['correlation']
#         })


#     return results

# def txtamapiano(request):
#     context = {}
#     LONG_AUDIO_DIR = r"C:\Users\Asamoah\Desktop\kofimusic"
#     if request.method == 'POST' and request.FILES.get('short_audio'):
#         # Save uploaded file
#         fs = FileSystemStorage()
#         short_audio = request.FILES['short_audio']
#         short_name = fs.save(short_audio.name, short_audio)
#         short_path = os.path.join(fs.location, short_name)

#         try:
#             # Process short audio file
#             short_time, short_amp = parse_txt_file(short_path)

#             if len(short_amp) == 0:
#                 raise ValueError("Short audio file is empty or malformed")

#             # Get all TXT files in the long audio directory
#             long_files = glob(os.path.join(LONG_AUDIO_DIR, "*.txt"))

#             all_results = []
#             processing_start = time.time()

#             for long_file in long_files:
#                 try:
#                     long_time, long_amp = parse_txt_file(long_file)

#                     if len(long_amp) == 0:
#                         continue  # Skip empty files

#                     if len(short_amp) > len(long_amp):
#                         continue  # Skip files shorter than the sample

#                     # Find matches
#                     top_matches = find_top_matches(short_amp, long_amp, long_time)

#                     if top_matches:
#                         all_results.append({
#                             'file_name': os.path.basename(long_file),
#                             'matches': top_matches,
#                             'samples': len(long_amp)
#                         })
#                     print(all_results)

#                     # Path to the JS file
#                     js_path = r"C:\Users\Asamoah\Desktop\kofi\aseda_a\adom\amapiano.js"

#                     # Convert to a JS-compatible format
#                     js_content = f"const audioMatches = {json.dumps(all_results, indent=4)};"

#                     # Write to the JS file
#                     with open(js_path, 'w') as js_file:
#                         js_file.write(js_content)

#                 except Exception as e:
#                     # Skip files that cause errors but continue with others
#                     continue

#             processing_time = round(time.time() - processing_start, 2)

#             context['results'] = {
#                 'short_file_name': short_audio.name,
#                 'short_samples': len(short_amp),
#                 'all_results': sorted(all_results, key=lambda x: max(m['correlation'] for m in x['matches']), reverse=True),
#                 'processing_time': processing_time,
#                 'files_processed': len(long_files),
#                 'files_matched': len(all_results),
#                 'error': None
#             }

#         except Exception as e:
#             context['results'] = {
#                 'error': str(e),
#                 'short_file_name': short_audio.name,
#                 'processing_time': 0,
#                 'files_processed': 0,
#                 'files_matched': 0
#             }

#         # Clean up - remove uploaded file
#         fs.delete(short_name)

#     return render(request, 'csvamapiano.html', context)



# import json
# import os
# from django.shortcuts import render
# from django.conf import settings

# def disamapiano(request):
#     # Path to the JS file
#     js_file_path = r'C:\Users\Asamoah\Desktop\kofi\aseda_a\adom\amapiano.js'

#     try:
#         # Read the file content
#         with open(js_file_path, 'r', encoding='utf-8') as file:
#             content = file.read()

#         # Extract the JSON part (remove the "const audioMatches = " prefix and semicolon)
#         json_start = content.find('[')
#         json_end = content.rfind(']') + 1
#         json_str = content[json_start:json_end]

#         # Parse the JSON data
#         audio_matches = json.loads(json_str)

#         # Pass the data to the template
#         context = {
#             'audio_matches': audio_matches
#         }

#         return render(request, 'disamapiano.html', context)

#     except FileNotFoundError:
#         return render(request, 'disamapiano.html', {
#             'error': 'File not found',
#             'audio_matches': []
#         })

#     except json.JSONDecodeError as e:
#         return render(request, 'disamapiano.html', {
#             'error': f'Error parsing JSON: {str(e)}',
#             'audio_matches': []
#         })

#     except Exception as e:
#         return render(request, 'disamapiano.html', {
#             'error': f'An error occurred: {str(e)}',
#             'audio_matches': []
#         })









from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
import os
import numpy as np
from scipy import signal
import time
from glob import glob

def ms_to_min_sec(ms):
    """Convert milliseconds to minutes:seconds.milliseconds format"""
    seconds = ms / 1000
    minutes = int(seconds // 60)
    seconds = seconds % 60
    return f"{minutes}:{seconds:06.3f}"

def parse_txt_file(file_path):
    """Parse TXT file with auto-detection of format (comma or tab separated)"""
    time_ms = []
    amplitude = []

    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()

            # Skip empty lines and comment lines
            if not line or line.startswith('#'):
                continue

            # Determine separator (comma or tab)
            if ',' in line:
                separator = ','
            elif '\t' in line:
                separator = '\t'
            else:
                continue  # Skip lines with unknown format

            try:
                t, amp = line.split(separator)
                time_ms.append(float(t))
                amplitude.append(float(amp))
            except ValueError:
                continue  # Skip malformed lines

    return np.array(time_ms), np.array(amplitude)

def find_top_matches(short_amp, long_amp, long_time, top_n=3, min_separation_ms=1000):
    """Find top N non-overlapping matches with highest correlation scores"""
    short_norm = (short_amp - np.mean(short_amp)) / (np.std(short_amp) + 1e-10)
    long_norm = (long_amp - np.mean(long_amp)) / (np.std(long_amp) + 1e-10)
    correlation = signal.correlate(long_norm, short_norm, mode='valid')
    window_size = len(short_amp)

    available_matches = len(correlation)
    if available_matches == 0:
        return []

    # Get all possible matches sorted by correlation score
    all_indices = np.argsort(correlation)[::-1]
    all_matches = []
    for pos in all_indices:
        start_ms = long_time[pos]
        end_ms = long_time[min(pos + window_size - 1, len(long_time)-1)]
        all_matches.append({
            'pos': pos,
            'start_ms': start_ms,
            'end_ms': end_ms,
            'correlation': float(correlation[pos])
        })

    # Select mutually exclusive matches
    selected_matches = []
    used_positions = set()

    for match in all_matches:
        # Check if current match overlaps with any selected match
        overlap = False
        for selected in selected_matches:
            if (match['start_ms'] <= selected['end_ms'] + min_separation_ms and
                match['end_ms'] >= selected['start_ms'] - min_separation_ms):
                overlap = True
                break

        if not overlap:
            selected_matches.append(match)
            used_positions.add(match['pos'])
            if len(selected_matches) >= top_n:
                break

    # Format results
    results = []
    for match in selected_matches:
        results.append({
            'start': ms_to_min_sec(match['start_ms']),
            'end': ms_to_min_sec(match['end_ms']),
            'correlation': match['correlation']
        })


        # # Path to the JS file
        # js_path = r"C:\Users\Asamoah\Desktop\kofi\aseda_a\adom\amapiano.js"

        # # Convert to a JS-compatible format
        # js_content = f"const audioMatches = {json.dumps(all_results, indent=4)};"

        # # Write to the JS file
        # with open(js_path, 'w') as js_file:
        #     js_file.write(js_content)


    return results



import os
import shutil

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

def txtamapiano(request):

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


    context = {}
    LONG_AUDIO_DIR = r"/home/kofi532/asedachorale/adom/amapiano songs"
    if request.method == 'POST' and request.FILES.get('short_audio'):
        # Save uploaded file
        fs = FileSystemStorage()
        short_audio = request.FILES['short_audio']
        short_name = fs.save(short_audio.name, short_audio)
        short_path = os.path.join(fs.location, short_name)

        try:
            # Process short audio file
            short_time, short_amp = parse_txt_file(short_path)

            if len(short_amp) == 0:
                raise ValueError("Short audio file is empty or malformed")

            # Get all TXT files in the long audio directory
            long_files = glob(os.path.join(LONG_AUDIO_DIR, "*.txt"))

            all_results = []
            processing_start = time.time()

            for long_file in long_files:
                try:
                    long_time, long_amp = parse_txt_file(long_file)

                    if len(long_amp) == 0:
                        continue  # Skip empty files

                    if len(short_amp) > len(long_amp):
                        continue  # Skip files shorter than the sample

                    # Find matches
                    top_matches = find_top_matches(short_amp, long_amp, long_time)

                    if top_matches:
                        all_results.append({
                            'file_name': os.path.basename(long_file),
                            'matches': top_matches,
                            'samples': len(long_amp)
                        })
                    print(all_results)

                    # Path to the JS file
                    js_path = r"/home/kofi532/asedachorale/adom/amapiano.js"

                    # Convert to a JS-compatible format
                    js_content = f"const audioMatches = {json.dumps(all_results, indent=4)};"

                    # Write to the JS file
                    with open(js_path, 'w') as js_file:
                        js_file.write(js_content)

                except Exception as e:
                    # Skip files that cause errors but continue with others
                    continue

            processing_time = round(time.time() - processing_start, 2)

            context['results'] = {
                'short_file_name': short_audio.name,
                'short_samples': len(short_amp),
                'all_results': sorted(all_results, key=lambda x: max(m['correlation'] for m in x['matches']), reverse=True),
                'processing_time': processing_time,
                'files_processed': len(long_files),
                'files_matched': len(all_results),
                'error': None
            }

        except Exception as e:
            context['results'] = {
                'error': str(e),
                'short_file_name': short_audio.name,
                'processing_time': 0,
                'files_processed': 0,
                'files_matched': 0
            }

        # Clean up - remove uploaded file
        fs.delete(short_name)

    return render(request, 'csvamapiano.html', context)



import json
import os
from django.shortcuts import render
from django.conf import settings

def disamapiano(request):
    # Path to the JS file
    js_file_path = r'/home/kofi532/asedachorale/adom/amapiano.js'

    try:
        # Read the file content
        with open(js_file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        # Extract the JSON part (remove the "const audioMatches = " prefix and semicolon)
        json_start = content.find('[')
        json_end = content.rfind(']') + 1
        json_str = content[json_start:json_end]

        # Parse the JSON data
        audio_matches = json.loads(json_str)

        # Pass the data to the template
        context = {
            'audio_matches': audio_matches
        }

        return render(request, 'disamapiano.html', context)

    except FileNotFoundError:
        return render(request, 'disamapiano.html', {
            'error': 'File not found',
            'audio_matches': []
        })

    except json.JSONDecodeError as e:
        return render(request, 'disamapiano.html', {
            'error': f'Error parsing JSON: {str(e)}',
            'audio_matches': []
        })

    except Exception as e:
        return render(request, 'disamapiano.html', {
            'error': f'An error occurred: {str(e)}',
            'audio_matches': []
        })






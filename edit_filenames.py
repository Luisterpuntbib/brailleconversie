import os
import re

root_dir = ''

# loopen door boekfolder, bestandsnaam van daisy-xml normaliseren zodat de bestandsnaam kan dienen als input voor andere formaten
for subdir, _, files in os.walk(root_dir):
    for file in files:
        # Controleer of het een XML-bestand is met '_daisy' in de naam
        if file.endswith(".xml") and "_daisy" in file:
            # Nieuwe bestandsnaam zonder '_daisy'
            new_file = re.sub(r'_daisy', '', file)

            # Volledige paden
            old_path = os.path.join(subdir, file)
            new_path = os.path.join(subdir, new_file)

            # Bestand hernoemen
            os.rename(old_path, new_path)
            print(f"Renamed: {file} -> {new_file}")

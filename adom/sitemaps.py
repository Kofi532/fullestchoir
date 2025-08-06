import json
from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from django.conf import settings
import os

class HymnSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.8

    def items(self):
        # Path to the JSON file
        json_file_path = os.path.join(settings.BASE_DIR, 'staticfiles', 'hymns.json')

        try:
            # Load the JSON file
            with open(json_file_path, 'r') as file:
                hymns_data = json.load(file)
            # Extract and return the list of hymn titles
            return [hymn['title'] for hymn in hymns_data]
        except FileNotFoundError:
            return []  # Return an empty list if the file is not found

    def location(self, item):
        # Generate the URL for each hymn based on its title
        return reverse('hymn_details', args=[item])

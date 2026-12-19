"""Fetch current data about artworks from the Rijksmuseum website.
Used by Comparing_data.ipynb. Written with the help of AI (Claude).
"""

import time
# load the tool that can pause the script

import pandas as pd
# load pandas and call it pd

import requests
# load the tool that asks websites for data

from tqdm import tqdm
# load the progress bar


DUTCH = 'http://vocab.getty.edu/aat/300388256'
# the code the museum uses for "this text is in Dutch"


def get_json(url):
    """Ask one web address for its data."""

    response = requests.get(url, timeout=30)
    # ask, and wait 30 seconds at most

    response.raise_for_status()
    # stop if the website answers with an error

    return response.json()
    # give back the data


def find_record_number(work):
    """Find the museum's record number for one work."""

    if 'id.rijksmuseum.nl' in work['Link_Rijks']:
        return work['Link_Rijks'].split('/')[-1]
    # new link: the number is the last part of the link

    results = get_json('https://data.rijksmuseum.nl/search/collection?objectNumber=' + work['Inventory_nr'])
    # old link: search for the inventory number

    return results['orderedItems'][0]['id'].split('/')[-1]
    # take the number from the first result


def dutch_texts(items):
    """Collect all the Dutch texts from a list."""

    texts = []
    # start with an empty list

    for item in items:
        for language in item.get('language', []):
        # look at the language of every text

            if language['id'] == DUTCH and item['content'] not in texts:
                texts.append(item['content'])
            # keep it if it is Dutch and not in the list yet

    return texts
    # give back the list


def find_size(record, side):
    """Find the height ('hoogte') or width ('breedte') of the painting."""

    for dimension in record['dimension']:
    # go through all the measurements

        names = [name['@value'] for name in dimension['classified_as'][0]['notation']]
        # what was measured, for example "hoogte"

        parts = [part['content'] for part in dimension.get('identified_by', [])]
        # which part was measured, for example "drager"

        if side in names and parts in ([], ['drager']):
            return dimension['value']
        # keep the size of the painting itself, not of the frame


def find_link(record, word):
    """Find the first link in the record that contains a certain word."""

    for item in record['subject_of']:
        for copy in item.get('digitally_carried_by', []):
            for place in copy.get('access_point', []):
            # go through all the links in the record

                if word in place['id']:
                    return place['id']
                # give back the first one that fits


def fetch_work(work):
    """Collect everything about one work, with 1880 next to today."""

    number = find_record_number(work)
    # find its record number

    record = get_json('https://data.rijksmuseum.nl/' + number + '?_profile=la-framed')
    # get the full record

    titles = dutch_texts(record['identified_by'])
    # collect all its Dutch titles

    return {
    # give back one row

        'CID': work['CID'],
        'Title_1880': work['Art_title'],
        'Title_now': titles[0],
        'Other_titles': ' | '.join(titles[1:]),
        'Artist_1880': work['Artist_name'],
        'Artist_now': dutch_texts(record['produced_by']['referred_to_by'])[0],
        'Year_1880': work['Art_Year'],
        'Date_now': dutch_texts(record['produced_by']['timespan']['identified_by'])[0],
        'Height_cm': find_size(record, 'hoogte'),
        'Width_cm': find_size(record, 'breedte'),
        'Inventory_nr': record['identified_by'][0]['content'],
        'Image_link': find_link(record, 'iiif'),
        'Museum_page': find_link(record, '/collectie/'),
        'Record_link': record['id'],
    }


def fetch_all(selection):
    """Fetch a whole selection of works and return them as one table."""

    rows = []
    # start with an empty list

    for position, work in tqdm(selection.iterrows(), total=len(selection)):
    # go through the works one by one, and show a progress bar

        try:
            rows.append(fetch_work(work))
        # fetch the work and keep its row

        except Exception as error:
            print('Problem with CID', work['CID'], error)
        # if it fails, tell me which one and carry on

        time.sleep(0.5)
        # pause briefly, to be polite to the website

    return pd.DataFrame(rows)
    # turn all the rows into one table

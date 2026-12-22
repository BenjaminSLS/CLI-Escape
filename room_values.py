castle_rooms = {
    'bedroom': {'window': None, 'hall': 'copper'},
    'window': {'bedroom': None},
    'hall': {'bedroom': 'copper', 'stairwell': None},
    'stairwell': {'hall': None, 'entry': None},
    'entry': {'stairwell': None, 'lower hall': None, 'courtyard': None, 'office': None},
    'office': {'entry': None, 'cabinent': 'gold'},
    'cabinent': {'office': 'gold'},
    'lower hall': {'entry': None, 'dining room': None},
    'dining room': {'lower hall': None, 'kitchen': 'silver'},
    'kitchen': {'dining room': 'silver', 'counter': None, 'lower hall': None},
    'counter': {'kitchen': None},
    'courtyard': {'entry': None, 'gate': 'gold'},
    'gate': {},
}

# Room a key is FOUND in -> the key.
keys = {
    'window': 'copper',
    'office': 'silver',
    'counter': 'gold',
}

# A string, or a tuple/list of strings, per room.
dialog = {
    'bedroom': ('What is going on here?', 'It seems so weird.'),
    'entry': 'Everything seems weird.',
    'dining room': 'This all seems quite odd.',
    'gate': 'The small castle stands behind you.',
    'cabinent': 'Mom!',
}

escape_rooms = {'gate', 'cabinent'}

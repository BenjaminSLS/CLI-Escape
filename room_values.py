"""Every room, its exits and their requirements."""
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

"""The location of every key and its location."""
keys = {
    'window': 'copper',
    'office': 'silver',
    'counter': 'gold',
}

"""All available dialog and the room it takes place in."""
dialog = {
    'bedroom': ('What is going on here?', 'It seems so weird.'),
    'entry': 'Everything seems weird.',
    'dining room': 'This all seems quite odd.',
    'gate': 'The small castle stands behind you.',
    'cabinent': 'Mom!',
}

"""The rooms which the player escapes through."""
escape_rooms = {'gate', 'cabinent'}

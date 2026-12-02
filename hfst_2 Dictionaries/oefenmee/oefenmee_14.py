# Maak voor deze oefen mee gebruik van onderstaande dictionary van dictionaries.
spelinfo = {
    'speler1': {
        'naam': 'Alice',
        'positie': {
            'x': 10,
            'y': 5
        },
        'inventaris': {
            'wapen': 'zwaard',
            'goud': 50,
            'bepantsering': "schild"
        }
    },
    'hacker': False,
    'speler2': {
        'naam': 'Bob',
        'positie': {
            'x': 2,
            'y': 8
        },
        'inventaris': {
            'wapen': 'boog',
            'goud': 9999999999
        },
        'hacker': True
    }
}
print(f"{spelinfo['speler2']['naam']}")
print(f"{spelinfo['speler1']['positie']}")
print(f"{spelinfo['speler2']['inventaris']['wapen']}")
spelinfo['speler2']["inventaris"]["goud"]=0
spelinfo["speler1"]["hacker"]=False
print(spelinfo)

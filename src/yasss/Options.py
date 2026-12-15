class Options:
    _defaults = {"port": 21, "host": "localhost", "username": None, "password": None}

    def __init__(self, **user_options):
        self._options = dict(Options._defaults)
        self._options.update(user_options)

    def __getitem__(self, key):
        return self._options[key]


options = Options(username="luca", password="asd", debug=True)

options["host"]

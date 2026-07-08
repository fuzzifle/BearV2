class Cache:

    """
    Simple in-memory cache.

    Stores frequently used notes so they
    don't have to be read from disk.
    """

    def __init__(self):

        self.data = {}



    def get(self, key):

        return self.data.get(key)



    def put(self, key, value):

        self.data[key] = value



    def contains(self, key):

        return key in self.data



    def clear(self):

        self.data.clear()
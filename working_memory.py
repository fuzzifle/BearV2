from collections import deque


class WorkingMemory:

    def __init__(self, max_items=20):

        self.max_items = max_items

        self.items = deque(maxlen=max_items)



    def add(self, item):

        """
        Add something to working memory.
        """

        self.items.append(item)



    def remove(self, item):

        if item in self.items:

            self.items.remove(item)



    def clear(self):

        self.items.clear()



    def all(self):

        return list(self.items)



    def latest(self, count=5):

        return list(self.items)[-count:]



    def contains(self, text):

        text = text.lower()

        for item in self.items:

            if text in str(item).lower():

                return True

        return False

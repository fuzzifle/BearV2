import os

from config import MARS_MEMORY_FOLDER

from memory.notes import read_note


class MemoryLoader:

    def __init__(self):

        self.index = {}



    def build_index(self):

        """
        Build a lightweight index of every markdown file.
        """

        self.index.clear()


        if not os.path.exists(MARS_MEMORY_FOLDER):

            return


        for filename in os.listdir(MARS_MEMORY_FOLDER):

            if not filename.endswith(".md"):

                continue


            path = os.path.join(
                MARS_MEMORY_FOLDER,
                filename
            )


            try:

                with open(
                    path,
                    "r",
                    encoding="utf-8"
                ) as f:

                    text = f.read()


            except:

                continue


            self.index[filename] = text.lower()



    def search(self, query):

        """
        Return matching note names.
        """

        query = query.lower()

        matches = []


        for filename, text in self.index.items():

            if query in text:

                matches.append(filename)


        return matches



    def load(self, filename):

        """
        Load one memory.
        """

        return read_note(filename)



    def load_related(self, query):

        """
        Search and load every relevant note.
        """

        results = []


        matches = self.search(query)


        for filename in matches:

            results.append(

                {

                    "file": filename,

                    "content": self.load(filename)

                }

            )


        return results
import json
import os
from datetime import datetime


class CoreMemory:


    def __init__(self, runtime):

        self.runtime = runtime

        self.file = os.path.join(
            "data",
            "core_memory.json"
        )

        self.memory = self.load()



    def load(self):

        os.makedirs(
            "data",
            exist_ok=True
        )


        if not os.path.exists(self.file):

            self.create()


        with open(
            self.file,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)



    def create(self):

        data = {

            "system_identity": {
                "project": "Mars",
                "version": "0.1"
            },

            "identity": {
                "name": None,
                "creator": None,
                "origin": None
            },

            "purpose": {
                "known": False,
                "description": None
            },

            "abilities": [],

            "limitations": [],

            "important_relationships": [],

            "core_events": [],

            "creation_date": str(datetime.now())

        }


        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4
            )



    def save(self):

        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.memory,
                f,
                indent=4
            )



    def get_identity(self):

        return self.memory["identity"]



    def add_identity_fact(
        self,
        key,
        value
    ):

        if key in self.memory["identity"]:

            self.memory["identity"][key] = value

            self.save()
import os
import json


DATA_FOLDER = "data"


BRAIN_STATE_FILE = os.path.join(
    DATA_FOLDER,
    "brain_state.json"
)


ATTENTION_FILE = os.path.join(
    DATA_FOLDER,
    "attention.json"
)



class Persistence:


    def __init__(self):

        os.makedirs(
            DATA_FOLDER,
            exist_ok=True
        )



    def save_json(
        self,
        path,
        data
    ):

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4
            )



    def load_json(
        self,
        path,
        default
    ):

        if not os.path.exists(path):

            return default


        try:

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as f:

                return json.load(f)


        except:

            return default



    def save_brain_state(
        self,
        state
    ):

        self.save_json(
            BRAIN_STATE_FILE,
            state
        )



    def load_brain_state(self):

        return self.load_json(

            BRAIN_STATE_FILE,

            {

                "current_focus": None,

                "active_goal": None,

                "last_shutdown": None

            }

        )



    def save_attention(
        self,
        attention
    ):

        self.save_json(
            ATTENTION_FILE,
            attention
        )



    def load_attention(self):

        return self.load_json(
            ATTENTION_FILE,
            {}
        )
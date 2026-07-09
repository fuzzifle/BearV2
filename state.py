import json
import os

from config import STATE_FILE


DEFAULT_STATE = {

    "conversation": [],

    "goals": [],

    "beliefs": [],

    "last_thought": None

}



def load_state():

    if not os.path.exists(STATE_FILE):

        save_state(DEFAULT_STATE)
        return DEFAULT_STATE


    try:

        with open(
            STATE_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

            return data


    except (
        json.JSONDecodeError,
        FileNotFoundError
    ):

        print(
            "State file corrupted. Resetting."
        )

        save_state(DEFAULT_STATE)

        return DEFAULT_STATE



def save_state(state):

    os.makedirs(
        os.path.dirname(STATE_FILE),
        exist_ok=True
    )


    with open(
        STATE_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            state,
            f,
            indent=4
        )
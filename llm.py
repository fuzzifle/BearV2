import requests

from config import (
    MODEL,
    OLLAMA_URL,
    PERSONALITY_FILE,
    SELF_MODEL_FILE
)



def read_file(path):

    try:

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            return f.read()

    except:

        return ""




def get_system_prompt():

    personality = read_file(
        PERSONALITY_FILE
    )


    self_model = read_file(
        SELF_MODEL_FILE
    )


    return f"""

You are Mars.

You are an AI system with a persistent architecture.

Personality:

{personality}


Self Model:

{self_model}


Important:

- Do not claim abilities you do not have.
- Do not invent experiences.
- If uncertain, say so.

"""




def ask(prompt):

    response = requests.post(

        OLLAMA_URL,

        json={

            "model": MODEL,

            "messages":[

                {
                    "role":"system",
                    "content":get_system_prompt()
                },

                {
                    "role":"user",
                    "content":prompt
                }

            ],

            "stream":False
        },

        timeout=120
    )


    data=response.json()


    return data["message"]["content"]
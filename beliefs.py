import json
import os
from datetime import datetime

from config import DATA_DIR
from memory.notes import write_note



class BeliefManager:


    def __init__(self, runtime):

        self.runtime = runtime

        self.file = os.path.join(
            DATA_DIR,
            "beliefs.json"
        )

        self.beliefs = self.load()



    def load(self):

        os.makedirs(
            DATA_DIR,
            exist_ok=True
        )

        if not os.path.exists(self.file):

            with open(
                self.file,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    {
                        "beliefs":[]
                    },
                    f,
                    indent=4
                )


        try:

            with open(
                self.file,
                "r",
                encoding="utf-8"
            ) as f:

                return json.load(f)["beliefs"]


        except:

            return []



    def save(self):

        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                {
                    "beliefs":self.beliefs
                },
                f,
                indent=4
            )



    def add_belief(
        self,
        statement,
        confidence,
        belief_type,
        category,
        evidence,
        source="experience"
    ):


        for belief in self.beliefs:


            if belief["statement"].lower() == statement.lower():

                self.update_belief(
                    belief,
                    confidence,
                    evidence
                )

                return



        belief = {


            "statement":statement,

            "type":belief_type,

            "category":category,

            "confidence":confidence,

            "evidence":[
                evidence
            ],

            "source":source,

            "created":
                str(datetime.now()),

            "updated":
                str(datetime.now())

        }


        self.beliefs.append(
            belief
        )


        self.save()

        self.export_obsidian()


        print(
            "New belief stored:",
            statement
        )



    def update_belief(
        self,
        belief,
        confidence,
        evidence
    ):


        belief["confidence"] = round(

            (
                belief["confidence"] * .7
                +
                confidence * .3
            ),

            3
        )


        belief["evidence"].append(
            evidence
        )


        belief["updated"] = str(
            datetime.now()
        )


        self.save()

        self.export_obsidian()



    def search(
        self,
        keyword
    ):

        return [

            b for b in self.beliefs

            if keyword.lower()
            in b["statement"].lower()

        ]



    def export_obsidian(self):


        text="# Mars Beliefs\n\n"


        for belief in self.beliefs:


            text += f"""
## {belief['statement']}


**Type:** {belief['type']}


**Category:** {belief['category']}


**Confidence:** {belief['confidence']}


### Evidence

"""


            for e in belief["evidence"]:

                text += f"- {e}\n"



            text += "\n---\n"



        write_note(
            "Beliefs.md",
            text
        )
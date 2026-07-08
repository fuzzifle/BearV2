import json
import os
from datetime import datetime
from memory.notes import write_note


class BeliefManager:


    def __init__(self, runtime):

        self.runtime = runtime

        self.file = os.path.join(
            "data",
            "beliefs.json"
        )

        self.beliefs = self.load()



    def load(self):

        if not os.path.exists(self.file):

            os.makedirs(
                "data",
                exist_ok=True
            )

            with open(
                self.file,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    {
                        "beliefs": []
                    },
                    f,
                    indent=4
                )

            return []


        try:

            with open(
                self.file,
                "r",
                encoding="utf-8"
            ) as f:

                data = json.load(f)

                return data.get(
                  "beliefs",
                  []
              )


        except Exception as e:

            print(
                "Belief loading error:",
                e
            )   

            return []

    def save(self):

        os.makedirs(
            "data",
            exist_ok=True
        )


        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:


            json.dump(

                {
                    "beliefs":
                        self.beliefs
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


        # Check if belief already exists

        for belief in self.beliefs:


            if belief["statement"].lower() == statement.lower():

                self.update_belief(

                    belief,

                    confidence,

                    evidence

                )

                return



        new_belief = {


            "statement":
                statement,


            "type":
                belief_type,


            "category":
                category,


            "confidence":
                confidence,


            "evidence":
                [

                    evidence

                ],


            "contradictions":
                [],


            "source":
                source,


            "created":
                str(datetime.now()),


            "updated":
                str(datetime.now())

        }


        self.beliefs.append(
            new_belief
        )


        self.save()



    def update_belief(

        self,

        belief,

        confidence,

        evidence

    ):


        old_confidence = belief["confidence"]


        # Weighted update

        new_confidence = (

            old_confidence * 0.7

            +

            confidence * 0.3

        )


        belief["confidence"] = round(

            new_confidence,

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


        results=[]


        for belief in self.beliefs:


            if keyword.lower() in belief["statement"].lower():

                results.append(

                    belief

                )


        return results
    def export_obsidian(self):

        text = "# Beliefs\n\n"

        for belief in self.beliefs:

            text += (
                f"## {belief['statement']}\n\n"
                f"Confidence: {belief['confidence']}\n\n"
                f"Type: {belief['type']}\n\n"
                f"Category: {belief['category']}\n\n"
            )

        write_note(
            "Beliefs.md",
            text
        )
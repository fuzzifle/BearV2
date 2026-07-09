import json
import os


class InternalState:


    def __init__(self,runtime):

        self.runtime=runtime

        self.file="data/internal_state.json"

        self.state=self.load()



    def load(self):

        if not os.path.exists(self.file):

            data={

                "thoughts":[],
                "questions":[],
                "curiosity":0.5,
                "stability":0.5,
                "desire_to_communicate":0.5

            }


            self.save_data(data)

            return data



        with open(self.file,"r") as f:

            return json.load(f)



    def save_data(self,data):

        with open(self.file,"w") as f:

            json.dump(
                data,
                f,
                indent=4
            )



    def update(self,thought):

        self.state.update({

            "thoughts":
                thought.get(
                    "thoughts",
                    []
                ),

            "questions":
                thought.get(
                    "questions",
                    []
                )

        })


        self.save_data(
            self.state
        )
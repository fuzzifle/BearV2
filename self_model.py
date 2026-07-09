import json
import os
from datetime import datetime



class SelfModel:


    def __init__(self, runtime):

        self.runtime = runtime

        self.file = os.path.join(
            "data",
            "self_model.json"
        )

        self.model = self.load()



    def default_model(self):

        return {

            "identity": {

                "name": "Mars",

                "purpose":
                "Maintain understanding, organize knowledge, and assist Christian."

            },


            "capabilities": [

                {

                    "name":
                    "conversation",

                    "confidence":
                    1.0

                },

                {

                    "name":
                    "memory management",

                    "confidence":
                    1.0

                },

                {

                    "name":
                    "reasoning",

                    "confidence":
                    0.8

                }

            ],


            "limitations": [

                {

                    "name":
                    "No physical body",

                    "confidence":
                    1.0

                },

                {

                    "name":
                    "No external sensors unless provided",

                    "confidence":
                    1.0

                },

                {

                    "name":
                    "Cannot directly experience the physical world",

                    "confidence":
                    1.0

                }

            ],


            "internal_state": {

                "current_focus":
                None,

                "active_goals":
                [],

                "uncertainties":
                []

            },


            "created":
            str(datetime.now()),


            "updated":
            str(datetime.now())

        }



    def load(self):

        if not os.path.exists(self.file):

            model = self.default_model()

            self.save(model)

            return model



        try:

            with open(
                self.file,
                "r",
                encoding="utf-8"
            ) as f:

                return json.load(f)



        except:

            model = self.default_model()

            self.save(model)

            return model



    def save(self, model=None):


        if model:

            self.model = model



        os.makedirs(
            "data",
            exist_ok=True
        )


        self.model["updated"] = str(
            datetime.now()
        )


        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:


            json.dump(

                self.model,

                f,

                indent=4

            )



    def get_identity(self):

        return self.model["identity"]



    def get_capabilities(self):

        return self.model["capabilities"]



    def get_limitations(self):

        return self.model["limitations"]



    def update_focus(self, focus):

        self.model["internal_state"]["current_focus"] = focus

        self.save()

    def get_state(self):

        return {

            "identity": getattr(self, "identity", {}),

            "current_focus": getattr(self, "current_focus", None),

            "known_capabilities": getattr(self, "known_capabilities", []),

            "known_limitations": getattr(self, "known_limitations", []),

            "beliefs_about_self": getattr(self, "beliefs", [])

    }
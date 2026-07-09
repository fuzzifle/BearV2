import json
import os
from datetime import datetime


class LearningEngine:

    def __init__(self, runtime):

        self.runtime = runtime

        from config import DATA_DIR

        self.file = os.path.join(
            DATA_DIR,
            "learning.json"
        )

        self.state = self.load()


    # ======================================================
    # Load
    # ======================================================

    def load(self):

        os.makedirs(
            DATA_DIR,
            exist_ok=True
        )

        if not os.path.exists(self.file):

            state = {

                "concepts": {},

                "history": [],

                "recent_learning": [],

                "statistics": {

                    "experiences": 0,

                    "concepts": 0,

                    "resolved_uncertainties": 0,

                    "new_uncertainties": 0

                }

            }

            self.save(state)

            return state

        try:

            with open(
                self.file,
                "r",
                encoding="utf-8"
            ) as f:

                return json.load(f)

        except Exception:

            state = {

                "concepts": {},

                "history": [],

                "recent_learning": [],

                "statistics": {

                    "experiences": 0,

                    "concepts": 0,

                    "resolved_uncertainties": 0,

                    "new_uncertainties": 0

                }

            }

            self.save(state)

            return state


    # ======================================================
    # Save
    # ======================================================

    def save(self, state=None):

        if state is not None:

            self.state = state

        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.state,
                f,
                indent=4
            )


    # ======================================================
    # Public State
    # ======================================================

    def get_state(self):

        return {

            "known_concepts":

                len(
                    self.state["concepts"]
                ),

            "recent_learning":

                self.state["recent_learning"][-5:],


            "statistics":

                self.state["statistics"]

        }


    # ======================================================
    # Begin Learning
    # ======================================================

    def learn(self, experience):

        prompt = f"""
You are Mars' learning system.

Your only job is to determine what was actually learned.

Do NOT try to be curious.

Do NOT invent questions.

Do NOT invent unknowns.

Most experiences produce ZERO uncertainty.

If something answers a previous question,
record it as resolved.

If the experience is completely understood,
do not create uncertainty.

Experience:

{experience}

Return ONLY valid JSON.

{{
    "concepts":[
        {{
            "name":"",
            "understanding":"",
            "confidence":0.0
        }}
    ],

    "resolved":[
        ""
    ],

    "new_uncertainties":[
        {{
            "question":"",
            "importance":0.0,
            "reason":""
        }}
    ],

    "summary":""
}}
"""

        self.runtime.llm.submit(

            prompt,

            callback=self.process,

            priority=35,

            source="learning",

            task_type="reasoning"

        )
    # ======================================================
    # Process Learning
    # ======================================================

    def process(self, result):

        print("\nLEARNING RESULT:")
        print(result)

        try:

            data = json.loads(result)

        except Exception as e:

            print("Learning parse error:", e)

            return

        stats = self.state["statistics"]

        stats["experiences"] += 1

        # ---------------------------------------------
        # Store Concepts
        # ---------------------------------------------

        for concept in data.get("concepts", []):

            name = concept.get(
                "name",
                ""
            ).strip()

            if not name:
                continue

            confidence = float(
                concept.get(
                    "confidence",
                    0.5
                )
            )

            understanding = concept.get(
                "understanding",
                ""
            )

            existing = self.state["concepts"].get(

                name,

                {

                    "understanding": "",

                    "confidence": 0.0,

                    "count": 0,

                    "last_updated": None

                }

            )

            existing["understanding"] = understanding

            existing["confidence"] = round(

                (

                    existing["confidence"]

                    * existing["count"]

                    + confidence

                )

                /

                (

                    existing["count"]

                    + 1

                ),

                3

            )

            existing["count"] += 1

            existing["last_updated"] = str(
                datetime.now()
            )

            self.state["concepts"][name] = existing

            stats["concepts"] += 1

        # ---------------------------------------------
        # Record Recent Learning
        # ---------------------------------------------

        summary = data.get(
            "summary",
            ""
        )

        if summary:

            self.state["recent_learning"].append(

                {

                    "time":

                        str(datetime.now()),

                    "summary":

                        summary

                }

            )

            self.state["recent_learning"] = (

                self.state["recent_learning"][-20:]

            )

        # ---------------------------------------------
        # Record History
        # ---------------------------------------------

        self.state["history"].append(data)

        self.state["history"] = self.state["history"][-100:]

        # ---------------------------------------------
        # Resolve Existing Uncertainties
        # ---------------------------------------------

        if hasattr(self.runtime, "uncertainty"):

            resolved = data.get("resolved", [])

            if resolved:

                self.runtime.uncertainty.resolve(
                    resolved
                )      

        new_uncertainties = []

        for item in data.get("new_uncertainties", []):

            importance = float(
                item.get(
                    "importance",
                    0.0
                )
            )

            if importance < 0.60:
                continue

            new_uncertainties.append(item)

        if hasattr(self.runtime, "uncertainty"):

            self.runtime.uncertainty.add(
                new_uncertainties
            )  

        self.save()

        self.export_obsidian()
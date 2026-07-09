import json
import os
from datetime import datetime

IGNORE_THRESHOLD = 0.20
THINK_THRESHOLD = 0.50
ASK_THRESHOLD = 0.85
DECAY_RATE = 0.90


class UncertaintyEngine:

    def __init__(self, runtime):
        self.runtime = runtime
        self.file = os.path.join("data", "uncertainty.json")
        self.state = self.load()

    def load(self):
        os.makedirs("data", exist_ok=True)

        if not os.path.exists(self.file):
            state = {
                "uncertainties": [],
                "contradictions": [],
                "confidence": 0.5
            }
            self.state = state
            self.save()
            return state

        try:
            with open(self.file, "r", encoding="utf-8") as f:
                text = f.read().strip()

            if not text:
                raise ValueError("Empty file")

            return json.loads(text)

        except Exception:
            state = {
                "uncertainties": [],
                "contradictions": [],
                "confidence": 0.5
            }
            self.state = state
            self.save()
            return state

    def save(self):
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(self.state, f, indent=4)

    def update_from_learning(self, learning):

        self.resolve(

            learning.get(

                "resolved",

                []

            )

        )

        self.add(

            learning.get(

                "new_uncertainties",

                []

            )

        )

        self.merge()

        self.decay()

        self.save()

    def get_uncertainties(self):

        return sorted(
            self.state["uncertainties"],
            key=lambda x: x["importance"],
            reverse=True
        )

    def get_open_questions(self):

        active = []

        for q in sorted(

            self.state["uncertainties"],

            key=lambda x: x["importance"],

            reverse=True

        ):

            if q["status"] != "open":

                continue

            if q["importance"] < 0.60:

                continue

            active.append({

                "question": q["question"],

                "importance": round(

                    q["importance"],

                    2

                )

            })

        return active[:3]

    def get_confidence(self):

        if not self.state["uncertainties"]:
            return 1.0

        total = sum(
            u["importance"]
            for u in self.state["uncertainties"]
            if u["status"] == "open"
        )

        confidence = max(
            0.0,
            min(1.0, 1.0 - total / 5.0)
        )

        self.state["confidence"] = round(confidence, 3)

        return self.state["confidence"]

    def get_state(self):

        return {
            "uncertainties": self.get_open_questions(),
            "contradictions": self.state["contradictions"][-5:],
            "confidence": self.get_confidence()
        }
    def add(self, uncertainties):

        for item in uncertainties:

            question = item["question"].strip()

            importance = float(
                item.get(
                    "importance",
                    0.5
                )
            )

            # Ignore tiny uncertainties

            if importance < 0.60:
                continue

            existing = None

            for q in self.state["uncertainties"]:

                if q["question"].lower() == question.lower():

                    existing = q

                    break

            if existing:

                existing["importance"] = min(

                    existing["importance"] + 0.05,

                    1.0

                )

            else:

                self.state["uncertainties"].append({

                    "question": question,

                    "importance": importance,

                    "status": "open",

                    "confidence": 0.0,

                    "created": str(datetime.now())

                })

        self.save()

    def resolve(self, resolved):

        changed = False

        for text in resolved:

            text = text.lower()

            for q in self.state["uncertainties"]:

                if q["status"] != "open":

                    continue

                if text in q["question"].lower():

                    q["status"] = "resolved"

                    q["importance"] = 0.0

                    q["confidence"] = 1.0

                    changed = True

        if changed:

            self.save()
    def decay(self):

        remaining = []

        for q in self.state["uncertainties"]:

            if q["status"] != "open":

                continue

            q["importance"] *= 0.95

            if q["importance"] > 0.20:

                remaining.append(q)

        self.state["uncertainties"] = remaining

        def merge(self):

            merged = []

            seen = set()

            for q in self.state["uncertainties"]:

                key = q["question"].lower()

                if key in seen:

                    continue

                seen.add(key)

                merged.append(q)

            self.state["uncertainties"] = merged

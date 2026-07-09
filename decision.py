from dataclasses import dataclass, field
from typing import List, Optional
import json
import os
import time


# ============================
# Decision Weights
# ============================

WEIGHTS = {
    "importance": 0.35,
    "goal": 0.20,
    "uncertainty": 0.15,
    "contradiction": 0.15,
    "novelty": 0.10,
    "recency": 0.05,
}


# ============================
# Decision Candidate
# ============================

@dataclass
class DecisionCandidate:

    name: str
    action: str
    reason: str

    importance: float = 0.5
    uncertainty: float = 0.5
    goal_relevance: float = 0.0
    contradiction: float = 0.0
    novelty: float = 0.5
    recency: float = 0.5

    score: float = 0.0

    metadata: dict = field(default_factory=dict)


# ============================
# Decision Engine
# ============================

class DecisionEngine:

    def __init__(self, runtime):

        self.runtime = runtime

        self.file = os.path.join(
            "data",
            "decision_state.json"
        )

        os.makedirs(
            "data",
            exist_ok=True
        )

        self.state = self.load()

    # ------------------------

    def load(self):

        if not os.path.exists(self.file):

            return {
                "history":[]
            }

        try:

            with open(
                self.file,
                "r",
                encoding="utf-8"
            ) as f:

                return json.load(f)

        except:

            return {
                "history":[]
            }

    # ------------------------

    def save(self):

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

    # ------------------------

    def decide(self):

        candidates = self.collect_candidates()

        if not candidates:

            return None

        for candidate in candidates:

            candidate.score = self.score(candidate)

        candidates.sort(

            key=lambda x:x.score,

            reverse=True

        )

        chosen = candidates[0]

        self.log(candidates, chosen)

        return chosen

    # ------------------------

    def score(self, candidate):

        return (

            candidate.importance
            * WEIGHTS["importance"]

            +

            candidate.goal_relevance
            * WEIGHTS["goal"]

            +

            candidate.uncertainty
            * WEIGHTS["uncertainty"]

            +

            candidate.contradiction
            * WEIGHTS["contradiction"]

            +

            candidate.novelty
            * WEIGHTS["novelty"]

            +

            candidate.recency
            * WEIGHTS["recency"]

        )

    # ------------------------

    def collect_candidates(self):

        candidates = []

        candidates.extend(

            self.focus_candidates()

        )

        candidates.extend(

            self.question_candidates()

        )

        candidates.extend(

            self.response_candidates()

        )

        candidates.extend(

            self.system_candidates()

        )

        return candidates

    # ------------------------

    def focus_candidates(self):

        results = []

        try:

            focus = self.runtime.focus.get_focus()

            if focus["name"]:

                results.append(

                    DecisionCandidate(

                        name=focus["name"],

                        action="THINK",

                        reason="Current focus",

                        importance=min(
                            focus["strength"]/100,
                            1
                        ),

                        uncertainty=self.uncertainty(),

                        contradiction=self.contradictions(),

                        goal_relevance=self.goal(
                            focus["name"]
                        ),

                        novelty=0.3,

                        recency=1.0

                    )

                )

        except:

            pass

        return results

    # ------------------------

    def question_candidates(self):

        results = []

        try:

            questions = self.runtime.internal_state.state.get(

                "questions",

                []

            )

            for q in questions:

                if isinstance(q,dict):

                    text = q.get(
                        "question",
                        ""
                    )

                    importance = q.get(
                        "importance",
                        0.5
                    )

                    reason = q.get(
                        "reason",
                        ""
                    )

                else:

                    text = str(q)

                    importance = 0.5

                    reason = ""

                results.append(

                    DecisionCandidate(

                        name=text,

                        action="ASK",

                        reason=reason,

                        importance=importance,

                        uncertainty=self.uncertainty(),

                        contradiction=self.contradictions(),

                        goal_relevance=self.goal(text),

                        novelty=0.7,

                        recency=0.8

                    )

                )

        except:

            pass

        return results

    # ------------------------

    def response_candidates(self):

        results = []

        try:

            history = self.runtime.conversation.history

            if history:

                last = history[-1]

                if last["role"] == "user":

                    text = last["content"]

                    importance = 0.4

                    if "?" in text:

                        importance = 0.9

                    elif len(text.split()) <= 4:

                        importance = 0.5

                    results.append(

                        DecisionCandidate(

                            name="Respond",

                            action="RESPOND",

                            reason="User initiated communication.",

                            importance=importance,

                            uncertainty=0.1,

                            contradiction=0,

                            goal_relevance=0.8,

                            novelty=0.8,

                            recency=1.0,

                            metadata={

                                "message":text

                            }

                        )

                    )

        except:

            pass

        return results

    # ------------------------

    def system_candidates(self):

        return [

            DecisionCandidate(

                name="Memory",

                action="CONSOLIDATE",

                reason="Maintain long-term memory.",

                importance=0.3,

                goal_relevance=0.2,

                uncertainty=0,

                contradiction=0,

                novelty=0.1,

                recency=0.2

            )

        ]

    # ------------------------

    def uncertainty(self):

        try:

            return 1-self.runtime.uncertainty.get_confidence()

        except:

            return 0.5

    # ------------------------

    def contradictions(self):

        try:

            state = self.runtime.uncertainty.get_state()

            return min(

                len(

                    state.get(
                        "contradictions",
                        []
                    )

                )/5,

                1

            )

        except:

            return 0

    # ------------------------

    def goal(self,text):

        goal = getattr(

            self.runtime,

            "active_goal",

            None

        )

        if not goal:

            return 0.2

        if text.lower() in str(goal).lower():

            return 1.0

        return 0.2

    # ------------------------

    def log(

        self,

        candidates,

        chosen

    ):

        self.state["history"].append({

            "time":time.time(),

            "action":chosen.action,

            "name":chosen.name,

            "score":round(
                chosen.score,
                3
            )

        })

        self.state["history"] = self.state["history"][-250:]

        self.save()

        print()

        print("========== DECISION ==========")

        for c in candidates:

            print(

                f"{c.action:<14}"

                f"{str(c.name)[:35]:<35}"

                f"{c.score:.3f}"

            )

        print()

        print(

            "Chosen:",

            chosen.action,

            "-", 

            chosen.name

        )

        print("==============================")
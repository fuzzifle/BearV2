import json


class BeliefEvaluator:


    def __init__(self, runtime):

        self.runtime = runtime



    def evaluate(self, analysis):

        prompt = f"""

You are Mars' belief evaluation system.

Your job is to decide if new information should become part of Mars' long-term memory.

Existing beliefs:

{json.dumps(
    self.runtime.beliefs.beliefs,
    indent=2
)}


New experience:

{analysis}


Rules:

- Only store meaningful long-term information.
- Store direct facts about Christian, projects, preferences, and interests.
- Do not store temporary conversation details.
- Do not invent information.
- Separate facts from guesses.
- Lower confidence for assumptions.
- Ignore greetings and meaningless statements.
- Repeated information can increase confidence.
- Predictions should have low confidence.
- Self descriptions from Christian are valid observations.


Return ONLY valid JSON.

Format:

{{
    "action": "add/update/ignore",

    "type": "observation/preference/project/concept/hypothesis/self_model",

    "statement": "clear belief statement",

    "confidence": 0.0,

    "category": "person/project/preference/concept",

    "evidence": "why this belief exists"
}}

"""


        self.runtime.llm.submit(

            prompt,

            callback=self.process,

            priority=30,

            source="belief"

        )



    def process(self, result):


        print(
            "\nBELIEF EVALUATION RAW:"
        )

        print(result)



        data = self.parse_json(result)

        if not isinstance(data, dict):

            print(
                "Invalid belief format:",
                data
            )       

            return

        if not data:

            print(
                "Belief evaluator failed to parse response."
            )

            return



        action = data.get(
            "action",
            "ignore"
        ).lower()



        print(
            "BELIEF ACTION:",
            action
        )



        if action == "ignore":

            print(
                "Ignoring memory."
            )

            return



        statement = data.get(
            "statement",
            ""
        )


        if not statement:

            return



        confidence = data.get(
            "confidence",
            0.5
        )


        try:

            confidence = float(
                confidence
            )

        except:

            confidence = 0.5



        confidence = max(
            0.0,
            min(
                confidence,
                1.0
            )
        )



        belief_type = data.get(
            "type",
            "observation"
        )


        category = data.get(
            "category",
            "concept"
        )


        evidence = data.get(
            "evidence",
            "experience"
        )



        if action in [
            "add",
            "update"
        ]:


            self.runtime.beliefs.add_belief(

                statement,

                confidence,

                belief_type,

                category,

                evidence,

                source="experience"

            )


            print(
                "Mars learned belief:",
                statement
            )



    def parse_json(self, text):

        try:

            data = json.loads(text)

            # If model returns a list, take first item
            if isinstance(data, list):

                if len(data) > 0:

                    return data[0]

                else:

                    return None


            return data


        except:


            # Attempt to recover JSON from text

            try:

                start = text.index("{")

                end = text.rindex("}") + 1


                cleaned = text[start:end]


                data = json.loads(cleaned)


                if isinstance(data, list):

                    if len(data) > 0:

                        return data[0]

                    return None


                return data


            except Exception as e:


                print(
                    "JSON recovery failed:",
                    e
                )


                return None
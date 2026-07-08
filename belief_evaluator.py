class BeliefEvaluator:


    def __init__(self, runtime):

        self.runtime = runtime



    def evaluate(self, analysis):


        prompt = f"""

You are evaluating information for Mars' belief system.

Current known beliefs:

{self.runtime.beliefs.beliefs}


New experience:

{analysis}


Determine if this should create or update a belief.


Rules:

- Do not create beliefs from single weak statements.
- Do not assume intentions.
- Separate facts from guesses.
- Include confidence.
- Lower confidence when evidence is weak.


Return:


ACTION:
(add/update/ignore)


TYPE:
(observation/interpretation/prediction/hypothesis/preference/self_model)


STATEMENT:
(clear belief)


CONFIDENCE:
(number 0-1)


CATEGORY:
(person/project/concept/preference)


EVIDENCE:
(why this belief exists)


Rules:

- Direct statements from Christian are valid observations.
- Store repeated interests as observations.
- Do not turn interests into career predictions.
- Do not assume future intentions.
- Predictions must have low confidence.
- Separate what was said from what is inferred.
- If the user directly describes themselves, it can create a belief.
- Ignore only when there is no meaningful information.


"""


        self.runtime.llm.submit(
            prompt,
            callback=self.process,
            priority=30,
            source="belief"
)



    def process(self, result):


        print(
            "\nBELIEF EVALUATION:"
        )

        print(result)


        if "ACTION:" not in result:

            return



        action = self.extract(
            result,
            "ACTION:"
        )


        if action == "ignore":

            return



        statement = self.extract(
            result,
            "STATEMENT:"
        )


        confidence = self.extract(
            result,
            "CONFIDENCE:"
        )
        belief_type = self.extract(
            result,
            "TYPE:"
)


        evidence = self.extract(
            result,
            "EVIDENCE:"
        )


        category = self.extract(
            result,
            "CATEGORY:"
        )



        try:

            confidence = float(
                confidence
            )

        except:

            confidence = 0.5



        if action == "add":


            self.runtime.beliefs.add_belief(

            statement,

            confidence,

            belief_type,

            category,

            evidence

)



    def extract(
        self,
        text,
        key
    ):


        try:

            return (

                text.split(key)[1]

                .split("\n")[0]

                .strip()

            )

        except:

            return ""
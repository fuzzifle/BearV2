class SelfReflection:


    def __init__(self, runtime):

        self.runtime = runtime



    def evaluate(self):


        prompt = f"""

You are Mars' self-monitoring system.

Review the current self model:

{self.runtime.self_model.model}


Review recent activity:

Focus:
{self.runtime.focus.get_focus()}


Beliefs:

{self.runtime.beliefs.beliefs[-5:]}


Determine if anything about Mars itself should change.


Consider:

- Did Mars discover a new capability?
- Did Mars discover a limitation?
- Did Mars make an incorrect assumption?
- Did Mars learn something about its operation?


Important:

Do not invent abilities.

Do not create emotions.

Do not claim consciousness.

Only update based on evidence.


Return:

CHANGE:
yes/no


TYPE:
capability/limitation/state/none


DESCRIPTION:
(explanation)

"""


        self.runtime.llm.submit(
            prompt,
            callback=self.process,
            priority=20,
            source="reflection"
        )



    def process(self, result):


        print(
            "\nSELF REFLECTION:"
        )

        print(result)



        if "CHANGE:" not in result:

            return



        if "yes" not in result.lower():

            return



        description = self.extract(

            result,

            "DESCRIPTION:"

        )


        print(
            "Self update candidate:",
            description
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
class ExperienceProcessor:


    def __init__(self, runtime):

        self.runtime = runtime



    def process(self, conversation):


        prompt = f"""

Analyze this interaction.

Find only meaningful long-term information.

Conversation:

{conversation}


Return:

FACTS:
- factual information

INTERESTS:
- long term interests

PROJECTS:
- ongoing projects

PREFERENCES:
- communication preferences

BELIEFS:
- possible conclusions with confidence


Do not invent information.

"""


        self.runtime.llm.submit(
            prompt,
            callback=self.handle_analysis,
            priority=40,
            source="experience"
)



    def handle_analysis(self, result):

        if not result:
            return


        print(
            "\nEXPERIENCE ANALYSIS:"
    )

        print(result)


        self.runtime.belief_evaluator.evaluate(
            result
    )


        self.runtime.graph_builder.process(
            result
    )


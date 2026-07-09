import json



class ExperienceProcessor:


    def __init__(
        self,
        runtime
    ):

        self.runtime = runtime



    def process(
        self,
        conversation,
        after=None
    ):


        prompt = f"""

You are Mars' experience processing system.

Analyze this interaction:

{conversation}


Your job is to decide whether this is a meaningful experience.


Return JSON ONLY:


{{
    "important": true,

    "summary":
    "short description of the experience",

    "importance":
    0-100,

    "topics":
    [
        "topic"
    ],

    "facts":
    [
        "directly observed information"
    ],

    "learning_value":
    "what Mars could learn from this",

    "belief_candidates":
    [
        "possible long term beliefs"
    ],

    "relationships":
    [
        {{
        "source":"",
        "relation":"",
        "target":""
        }}
    ]
}}



Rules:

- Do not invent information.
- Separate facts from assumptions.
- Do not create beliefs from guesses.
- Identity information is important.
- Creator relationships are important.
- Long-term projects are important.
- Casual greetings are usually not important.
- Unknown information is valuable.
- If uncertain, lower confidence instead of guessing.

"""


        self.runtime.llm.submit(

            prompt,

            callback=lambda result: self.handle_result(
                result,
                after
            ),

            priority=40,

            source="experience"

        )



    def handle_result(
        self,
        result,
        after=None
    ):


        print(
            "\nEXPERIENCE ANALYSIS:"
        )

        print(result)



        try:

            data = json.loads(
                result
            )


        except Exception as e:

            print(
                "Experience parsing error:",
                e
            )

            return



        important = data.get("important", False)

        if not important:
            print("Low-importance experience. Skipping deep learning.")



        summary = data.get("summary", "")
        importance = data.get("importance", 20)
        topics = data.get("topics", [])

        # Always remember the experience
        if summary:
            print("Experience callback running")
            self.runtime.episodic.remember(
                
                content=summary,
                importance=importance,
                source="conversation",
                topics=topics
            )

        # Only perform expensive learning for important events
        if important:

            self.runtime.learning.learn(summary)

            facts = data.get("facts", [])

            if facts:
                self.runtime.belief_evaluator.evaluate(
                    json.dumps(facts)
                )

            relationships = data.get("relationships", [])

            if relationships:
                self.process_relationships(relationships)
        if after:
            after()



    def process_relationships(
        self,
        relationships
    ):


        for relationship in relationships:


            source = relationship.get(
                "source"
            )


            relation = relationship.get(
                "relation"
            )


            target = relationship.get(
                "target"
            )


            if not source or not relation or not target:

                continue



            self.runtime.knowledge.add_node(

                source,

                "concept"

            )


            self.runtime.knowledge.add_node(

                target,

                "concept"

            )


            self.runtime.knowledge.connect(

                source,

                relation,

                target

            )
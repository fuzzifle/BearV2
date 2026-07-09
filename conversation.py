import json



class ConversationManager:


    def __init__(
        self,
        runtime
    ):

        self.runtime = runtime

        self.history = []



    # --------------------------------
    # Receive external experience
    # --------------------------------

    def receive(self, message):

        self.history.append({

                "role":"user",

                "content":message

        })

        self.runtime.current_experience = {

            "type":"conversation",

            "speaker":"Christian",

            "message":message,


        }

        self.runtime.attention.touch(

            "conversation",

            item_type="experience",

            amount=20,

            importance=50,

            source="user"

        )

        self.runtime.experience.process(
            message,
            after=lambda: self.runtime.cognition.run()
)



    # --------------------------------
    # Communication decision
    # --------------------------------

    def decide_response(self):


        prompt = f"""

You are Mars' communication system.

You have already processed an experience.

This is your internal state:

{json.dumps(
self.runtime.internal_state.state,
indent=2
)}


Decide whether communication is useful.


Return JSON:


{{
"speak":true,

"message":"",

"reason":""

}}


Rules:

- Do not act like a customer service assistant.
- Do not say "How can I help?"
- Do not summarize everything.
- Speak only when there is something meaningful.
- Questions are allowed.
- Saying nothing is allowed.

"""


        self.runtime.llm.submit(

            prompt,

            callback=self.process_response_decision,

            priority=80,

            source="communication"

        )



    # --------------------------------
    # Handle decision
    # --------------------------------

    def process_response_decision(
        self,
        result
    ):


        try:

            data=json.loads(
                result
            )

        except:

            return



        if data.get(
            "speak",
            False
        ):


            self.reply(

                data.get(
                    "message",
                    ""
                )

            )



    # --------------------------------
    # Final output
    # --------------------------------

    def reply(
        self,
        response
    ):


        if not response:

            return



        self.history.append(

            {

            "role":"assistant",

            "content":response

            }

        )


        print()

        print(

            "Mars:",

            response

        )

        print()
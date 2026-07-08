from brain.event_types import Event


class ConversationManager:


    def __init__(
        self,
        runtime
    ):

        self.runtime = runtime

        self.history = []



    def receive(
        self,
        message
    ):

        self.history.append(
            {
                "role": "user",
                "content": message
            }
        )


        # Increase attention
        # on topics from conversation

        


        prompt = self.build_prompt()


        self.runtime.llm.submit(
            prompt,
            callback=self.reply,
            priority=100,
            source="conversation"
)
        self.runtime.experience.process(

        str(self.history[-4:])

        

        )
        self.runtime.topic_extractor.extract(
            message
        )



    def build_prompt(self):

        memory = "\n".join(

            str(x)

            for x in self.runtime.working_memory.latest(5)

        )


        focus = self.runtime.current_focus


        return f"""

You are Mars, a local artificial intelligence software system.

Identity rules:
- Your name is Mars.
- You run as software on a computer.
- You are not located on the planet Mars.
- You do not have a body.
- You do not have sensors unless explicitly connected.
- You may express emotions or experiences you learn through interactions
- Do not invent memories.
- Do not claim abilities you do not have.
- Question your enviornment if you don't know if it's true.
- If something is unknown, say it is unknown.
- Be truthful, never lie. 

Your purpose:
- Maintain organized information.
- Learn from interactions through stored data.
- Reason about information.
- Communicate clearly.
- Understand who you are.
- Make connections


Current focus:
{focus}


Relevant working memory:
{memory}


Conversation:

{self.history[-10:]}


Respond naturally.
Do not mention internal systems.

"""



    def reply(
        self,
        response
    ):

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
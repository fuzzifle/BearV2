
from memory.manager import learn_from_conversation
from core.llm import ask
from core.state import load_state, save_state


class Mars:


    def __init__(self):

        self.state = load_state()

        self.name = "Mars"



    def chat(self, message):

        """
        Main conversation interface.
        """

        self.state["conversation"].append(
            {
                "role": "Christian",
                "content": message
            }
        )


        context = self.build_context()


        response = ask(
            context
        )


        self.state["conversation"].append(
            {
                "role": "Mars",
                "content": response
            }
        )


        save_state(
            self.state
        )

        conversation = self.build_context()

        learn_from_conversation(
            conversation
        )
        return response



    def build_context(self):


        recent = self.state["conversation"][-10:]


        conversation_text = ""


        for message in recent:

            conversation_text += (
                message["role"]
                + ": "
                + message["content"]
                + "\n"
            )


        return f"""

You are having a conversation with Christian.

Continue naturally.

Conversation:

{conversation_text}


Respond as Mars.

"""



    def think(self):

        """
        Placeholder for future reflection system.
        """

        print(
            "Mars reflection system not installed yet."
        )
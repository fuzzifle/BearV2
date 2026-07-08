class TopicExtractor:


    def __init__(self, runtime):

        self.runtime = runtime



    def extract(self, text):


        prompt = f"""

Analyze this message.

Find important topics.

Message:

{text}


Return only:

TOPICS:

- topic name | type | importance


Examples:

Drone Project | project | 90

Aerospace Engineering | interest | 80


Do not invent topics.

"""


        self.runtime.llm.submit(

            prompt,

            self.process

        )



    def process(self, result):


        if "TOPICS:" not in result:

            return


        lines = result.split("\n")


        for line in lines:


            if "|" not in line:

                continue


            parts = [

                x.strip()

                for x in line.split("|")

            ]


            if len(parts) != 3:

                continue


            name = parts[0]

            item_type = parts[1]


            try:

                importance = float(parts[2])

            except:

                importance = 50



            self.runtime.attention.touch(

                name,

                item_type=item_type,

                amount=10,

                importance=importance,

                source="conversation"

            )
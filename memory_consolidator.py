import json
import os
from datetime import datetime

from memory.notes import write_note



class MemoryConsolidator:


    def __init__(self, runtime):

        self.runtime = runtime



    def consolidate(self):

        print(
            "\n--- Memory Consolidation ---"
        )


        memories = self.runtime.episodic.get_unconsolidated()


        if not memories:

            print(
                "No memories require consolidation."
            )

            return



        prompt = f"""

You are Mars' memory consolidation system.

Organize these experiences into long-term knowledge.

Experiences:

{json.dumps(memories, indent=2)}


Return JSON ONLY:

{{
"summary":
"overall understanding",

"concepts":
[
    {{
    "name":"",
    "category":"",
    "description":""
    }}
],

"connections":
[
    {{
    "source":"",
    "relation":"",
    "target":""
    }}
],

"beliefs":
[
    {{
    "statement":"",
    "confidence":0.0,
    "category":""
    }}
]
}}


Rules:

- Merge duplicate information.
- Do not create unnecessary concepts.
- Do not create empty connections.
- Prefer existing concepts.
- Only store meaningful long-term information.
"""


        self.runtime.llm.submit(

            prompt,

            callback=self.process,

            priority=20,

            source="consolidation"

        )



    def process(self, result):

        print(
            "\nCONSOLIDATION RESULT:"
        )

        print(result)



        try:

            data=json.loads(result)


        except Exception as e:

            print(
                "Consolidation parsing error:",
                e
            )

            return



        self.update_graph(
            data
        )


        self.update_obsidian(
            data
        )


        self.mark_finished()



    def update_graph(self,data):


        for concept in data.get(
            "concepts",
            []
        ):

            self.runtime.knowledge.add_node(

                concept["name"],

                concept["category"]

            )



        for connection in data.get(
            "connections",
            []
        ):


            self.runtime.knowledge.connect(

                connection["source"],

                connection["relation"],

                connection["target"]

            )



    def update_obsidian(self,data):


        text = "# Mars Knowledge Summary\n\n"


        text += data.get(
            "summary",
            ""
        )


        text += "\n\n## Concepts\n"



        for concept in data.get(
            "concepts",
            []
        ):


            text += (

                "\n### "

                + concept["name"]

                + "\n\n"

                + concept["description"]

                + "\n"

            )



        text += "\n## Connections\n"



        for c in data.get(
            "connections",
            []
        ):


            text += (

                f"- [[{c['source']}]] "

                f"{c['relation']} "

                f"[[{c['target']}]]\n"

            )



        write_note(

            "Mars Knowledge.md",

            text

        )



    def mark_finished(self):


        for memory in self.runtime.episodic.get_unconsolidated():

            self.runtime.episodic.mark_consolidated(

                memory["id"]

            )


        print(
            "Memory consolidation complete."
        )
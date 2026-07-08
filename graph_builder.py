from memory.notes import write_note

class GraphBuilder:


    def __init__(self, runtime):

        self.runtime = runtime



    def process(self, information):


        prompt = f"""

        You are Mars' knowledge graph builder.

        Analyze this information:

        {information}


        Extract meaningful entities and relationships.


        Rules:

        - Only include important concepts.
        - Do not invent information.
        - Use existing names when possible.
        - Keep relationships simple.


        Return:

        NODES:

        name | type


        RELATIONSHIPS:

        source | relation | target


        Example:


        NODES:

        Drone Project | project

        Flight Controller | hardware


        RELATIONSHIPS:

        Christian | created | Drone Project

        Drone Project | uses | Flight Controller

        """


        self.runtime.llm.submit(
            prompt,
            callback=self.process,
            priority=25,
            source="graph"
        )



    def parse(self, result):


        print(
            "\nGRAPH UPDATE:"
        )

        print(result)



        nodes = []

        relationships = []


        mode = None


        for line in result.split("\n"):


            line=line.strip()


            if not line:

                continue



            if line.startswith("NODES"):

                mode="nodes"

                continue



            if line.startswith("RELATIONSHIPS"):

                mode="relationships"

                continue



            if "|" not in line:

                continue



            parts=[

                x.strip()

                for x in line.split("|")

            ]



            if mode=="nodes" and len(parts)==2:


                nodes.append(parts)



            elif mode=="relationships" and len(parts)==3:


                relationships.append(parts)



        for node in nodes:


            self.runtime.knowledge.add_node(

                node[0],

                node[1]

            )



        for relation in relationships:


            self.runtime.knowledge.connect(

                relation[0],

                relation[1],

                relation[2]

            )
    def export_obsidian(self):

        graph = self.runtime.knowledge.graph

        text = "# Knowledge Graph\n\n"

        text += "## Entities\n\n"

        for entity in graph["entities"]:

            text += (
                f"- [[{entity['name']}]] "
                f"({entity['type']})\n"
            )

        text += "\n## Connections\n\n"

        for connection in graph["connections"]:

            text += (
                f"- [[{connection['source']}]] "
                f"{connection['relation']} "
                f"[[{connection['target']}]]\n"
            )

        write_note(
            "Knowledge Graph.md",
            text
        )

        self.export_obsidian()
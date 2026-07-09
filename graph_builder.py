from memory.notes import write_note
import os
import re


class GraphBuilder:


    def __init__(self, runtime):

        self.runtime = runtime



    def process(self, information):

        prompt = f"""

You are Mars' long-term knowledge graph builder.

Analyze this information:

{information}


Your job is to create useful knowledge nodes and connections.

Only store meaningful information.

Do not invent facts.


Return exactly:


NODES:

Name | Type | Description


RELATIONSHIPS:

Source | Relationship | Target | Context



Rules:

- Every node must have a useful description.
- Do not create empty concepts.
- Do not create nodes for common words.
- Prefer important people, projects, ideas, technologies, skills, goals.
- Existing concepts should be expanded instead of duplicated.
- Relationships must explain why two things connect.


Example:

NODES:

Drone Project | project | A custom drone being developed by Christian.

Flight Controller | hardware | Electronics board controlling drone flight.


RELATIONSHIPS:

Christian | created | Drone Project | Christian is developing this project.

Drone Project | uses | Flight Controller | The controller manages the drone.


Information:

{information}

"""


        self.runtime.llm.submit(

            prompt,

            callback=self.parse,

            priority=25,

            source="graph_builder"

        )




    def parse(self, result):


        print("\nGRAPH UPDATE:")
        print(result)


        nodes = []

        relationships = []

        mode = None



        for line in result.splitlines():

            line=line.strip()


            if not line:

                continue



            if line.upper().startswith("NODES"):

                mode="nodes"

                continue



            if line.upper().startswith("RELATIONSHIPS"):

                mode="relationships"

                continue



            if "|" not in line:

                continue



            parts=[

                x.strip()

                for x in line.split("|")

            ]



            if mode=="nodes" and len(parts)>=3:

                nodes.append(

                    {

                    "name":parts[0],

                    "type":parts[1],

                    "description":parts[2]

                    }

                )



            elif mode=="relationships" and len(parts)>=4:

                relationships.append(

                    {

                    "source":parts[0],

                    "relation":parts[1],

                    "target":parts[2],

                    "context":parts[3]

                    }

                )




        self.update_graph(

            nodes,

            relationships

        )



        self.export_obsidian()



    def update_graph(
        self,
        nodes,
        relationships
    ):


        for node in nodes:


            self.runtime.knowledge.add_node(

                node["name"],

                node["type"],

                description=node["description"]

            )



        for relation in relationships:


            self.runtime.knowledge.connect(

                relation["source"],

                relation["relation"],

                relation["target"],

                relation["context"]

            )





    def export_obsidian(self):


        graph = self.runtime.knowledge.graph


        text="# Mars Knowledge Graph\n\n"


        text+="## Entities\n\n"


        for node in graph["nodes"]:


            text += (

                f"## [[{node['name']}]]\n\n"

                f"**Type:** {node.get('type','unknown')}\n\n"

                f"{node.get('description','')}\n\n"

                "---\n\n"

            )



        text+="\n## Connections\n\n"


        for connection in graph["connections"]:


            text += (

                f"- [[{connection['source']}]] "

                f"**{connection['relation']}** "

                f"[[{connection['target']}]]\n\n"

                f"Context: {connection.get('context','')}\n\n"

            )



        write_note(

            "Knowledge Graph.md",

            text

        )
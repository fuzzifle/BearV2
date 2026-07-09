import json
import os
from datetime import datetime

from memory.notes import write_note


class KnowledgeGraph:


    def __init__(self, runtime):

        self.runtime = runtime

        self.file = os.path.join(
            "data",
            "knowledge_graph.json"
        )

        self.graph = self.load()



    # -------------------------
    # Loading
    # -------------------------

    def load(self):

        if not os.path.exists(self.file):

            return {
                "nodes": [],
                "connections": []
            }


        try:

            with open(
                self.file,
                "r",
                encoding="utf-8"
            ) as f:

                data = json.load(f)


            if "nodes" not in data:
                data["nodes"] = []

            if "connections" not in data:
                data["connections"] = []


            return data


        except Exception as e:

            print(
                "Graph load error:",
                e
            )

            return {
                "nodes": [],
                "connections": []
            }



    # -------------------------
    # Save
    # -------------------------

    def save(self):

        os.makedirs(
            "data",
            exist_ok=True
        )


        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.graph,
                f,
                indent=4
            )



    # -------------------------
    # Nodes
    # -------------------------

    def add_node(
        self,
        name,
        node_type,
        confidence=1.0,
        description=""
        ):


        for node in self.graph["nodes"]:


            if node["name"].lower() == name.lower():


                node["confidence"] = max(
                    node["confidence"],
                    confidence
                )


                node["updated"] = str(
                    datetime.now()
                )


                self.save()

                return node



        node = {

            "name":
                name,

            "type":
                node_type,

            "confidence":
                confidence,

            "created":
                str(datetime.now()),

            "updated":
                str(datetime.now())

        }


        self.graph["nodes"].append(

        {
        "name": name,
        "type": node_type,
        "confidence": confidence,
        "description": description,
        "created": str(datetime.now())

}

)


        self.save()


        return node



    # -------------------------
    # Connections
    # -------------------------

    def connect(
        self,
        source,
        relation,
        target,
        context=""
    ):


        self.add_node(
            source,
            "unknown"
        )

        self.add_node(
            target,
            "unknown"
        )


        connection = {

        "source":source,

        "relation":relation,

        "target":target,

        "context":context

        }


        for existing in self.graph["connections"]:

            if (
                existing["source"] == source
                and existing["relation"] == relation
                and existing["target"] == target
            ):

                return



        self.graph["connections"].append(
            connection
        )


        self.save()



    # -------------------------
    # Search
    # -------------------------

    def find(
        self,
        name
    ):


        results = []


        for node in self.graph["nodes"]:

            if name.lower() in node["name"].lower():

                results.append(
                    node
                )


        return results



    def related_to(
        self,
        name
    ):


        results = []


        for connection in self.graph["connections"]:


            if connection["source"] == name:

                results.append(
                    connection
                )


            elif connection["target"] == name:

                results.append(
                    connection
                )


        return results



    # -------------------------
    # Obsidian Export
    # -------------------------

    def export_obsidian(self):


        text = "# Mars Knowledge Graph\n\n"


        text += "## Nodes\n\n"


        for node in self.graph["nodes"]:


            text += (

                f"- [[{node['name']}]] "
                f"({node['type']})\n"

            )


        text += "\n\n## Connections\n\n"


        for c in self.graph["connections"]:


            text += (

                f"- [[{c['source']}]] "
                f"{c['relation']} "
                f"[[{c['target']}]]\n"

            )



        write_note(
            "Knowledge Graph.md",
            text
        )
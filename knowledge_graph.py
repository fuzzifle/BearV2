import json
import os
from datetime import datetime



class KnowledgeGraph:


    def __init__(self, runtime):

        self.runtime = runtime

        self.file = os.path.join(

            "data",

            "knowledge_graph.json"

        )

        self.graph = self.load()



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

                return json.load(f)


        except:

            return {

                "nodes": [],

                "connections": []

            }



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



    def add_node(

        self,

        name,

        node_type,

        confidence=1.0

    ):


        for node in self.graph["nodes"]:

            if node["name"].lower() == name.lower():

                return



        self.graph["nodes"].append(

            {

                "name":
                    name,

                "type":
                    node_type,

                "confidence":
                    confidence,

                "created":
                    str(datetime.now())

            }

        )


        self.save()



    def connect(

        self,

        source,

        relation,

        target

    ):


        connection = {


            "source":
                source,


            "relation":
                relation,


            "target":
                target

        }


        if connection not in self.graph["connections"]:

            self.graph["connections"].append(

                connection

            )


        self.save()



    def related_to(

        self,

        name

    ):


        results=[]


        for connection in self.graph["connections"]:


            if connection["source"] == name:

                results.append(connection)


            if connection["target"] == name:

                results.append(connection)


        return results
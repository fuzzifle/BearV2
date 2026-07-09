from dataclasses import dataclass, asdict
from time import time



@dataclass
class AttentionItem:

    name: str

    item_type: str

    score: float

    importance: float

    source: str

    metadata: dict

    last_update: float

    age: float = 0



class AttentionManager:


    def __init__(self):

        self.items = {}



    def touch(
        self,
        name,
        item_type="topic",
        amount=10,
        importance=50,
        source="conversation",
        metadata=None
    ):


        if metadata is None:

            metadata = {}


        now = time()


        if name not in self.items:


            self.items[name] = AttentionItem(

                name=name,

                item_type=item_type,

                score=amount,

                importance=importance,

                source=source,

                metadata=metadata,

                last_update=now

            )


        else:


            item = self.items[name]


            # New information gives attention boost

            item.score += amount


            # Importance should slowly update

            item.importance = (

                item.importance * 0.8

                +

                importance * 0.2

            )


            item.last_update = now

            item.age = 0



    def decay(self):


        now = time()


        remove = []


        for name,item in self.items.items():


            elapsed = now - item.last_update


            item.age += elapsed



            #
            # Natural forgetting
            #

            item.score *= 0.95



            #
            # Important concepts decay slower
            #

            if item.importance > 80:

                item.score *= 1.02



            #
            # Remove forgotten items
            #

            if item.score < 0.5:

                remove.append(name)



        for name in remove:

            del self.items[name]



    def top(self, count=5):


        now = time()


        def attention_value(item):


            recency = 1 / (
                1 + ((now - item.last_update) / 60)
            )


            importance = (
                item.importance / 100
            )


            return (

                item.score

                *

                importance

                *

                recency

            )



        return sorted(

            self.items.values(),

            key=attention_value,

            reverse=True

        )[:count]



    def serialize(self):


        return {

            name:

            asdict(item)

            for name,item

            in self.items.items()

        }



    def load(self,data):


        for name,item in data.items():


            self.items[name] = AttentionItem(

                **item

            )
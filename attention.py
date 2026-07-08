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

            item.score += amount

            item.importance = max(
                item.importance,
                importance
            )

            item.last_update = now



    def decay(
        self,
        rate=0.98
    ):


        for item in self.items.values():

            item.score *= rate



    def top(
        self,
        count=5
    ):

        return sorted(

            self.items.values(),

            key=lambda x:
                x.score * (x.importance / 100),

            reverse=True

        )[:count]



    def serialize(self):

        return {

            name:
            asdict(item)

            for name,item

            in self.items.items()

        }



    def load(
        self,
        data
    ):

        for name,item in data.items():

            self.items[name] = AttentionItem(

                **item

            )
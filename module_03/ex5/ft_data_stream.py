import random
import typing


NAMES = [
    "P. Anthony Doubligné",
    "Richard B. Long",
    "Hugh G. Rection",
    "Bartholomew Picklewhistle",
    "Leron Blumenfield",
    "Dingus Alexander McFluff",
    "Ben Jamin Dover",
    "Sir Reginald Von Cheeks",
    "Boris Ivanovich Butterpants",
    "Mike Oxbig",
    "Cornelius F. Wobblebottom",
    "Seymour A. Butts",
    "Bobert Jefferson Noodleman",
    "Hugh Janus",
    "Winston P. Fartington",
    "Abdul Karim McNugget",
    "Peter B. Stiff",
    "Moe Lester Picklesworth",
    "Gerald E. Gobblecock",
    "Leonardo DiCaprisun",
    "Osama Bin Liftin",
    "Rufus D. Bumblecheeks",
    "Dixon Cider",
    "Obadiah Montgomery Flapjack",
    "Wilbur J. McDingle",
    "Harry P. Ness",
    "Gustav Von Schnitzel",
    "Chadwick B. Thunderpants",
    "Ahmed Ibrahim Al-Potato",
    "Nigel T. Bottomsworth",
    "Phil McCracken",
    "Horatio Benedict Cucumber",
    "Barry D. McCockiner",
    "Jamal Antonio Spaghettini",
    "Alfredo Linguini Johnson",
    "Oliver Klozoff",
    "Demetrius P. Wigglesworth",
    "Eduardo Pablo Escoburger",
    "Benedict Cumberpickle",
    "Mustafa Habibi Longbottom",
]

ACTIONS = [
    "Eating",
    "Sleeping",
    "Dancing",
    "Running",
    "Sneezing",
    "Burping",
    "Farting",
    "Moonwalking",
    "Screaming",
    "Meditating",
    "Procrastinating",
    "Overthinking",
    "Flexing",
    "Belly Dancing",
    "Tax Evading",
    "Chicken Chasing",
    "Goblin Hunting",
    "Aggressively Snoring",
    "Finger Painting",
    "Bread Wrestling",
    "Nose Picking",
    "Toilet Camping",
    "Carpet Licking",
    "Banana Peeling",
    "Potato Farming",
    "Goat Whispering",
    "Existential Crying",
    "Pigeon Negotiating",
    "Sock Stealing",
    "Refrigerator Hugging",
    "Competitive Napping",
    "Violently Sneezing",
    "Microwave Staring",
    "Eyebrow Wiggling",
    "Cheese Smuggling",
    "Suspiciously Walking",
    "Uncontrollably Giggling",
    "Cabbage Worshipping",
    "Questioning Reality",
    "Doing Nothing",
]


def gen_event(count: int = 1) -> typing.Generator[tuple[str, str], None, None]:
    for i in range(count):
        name = random.choice(NAMES)
        action = random.choice(ACTIONS)
        yield (name, action)


def consume_event(
        event_list: list) -> typing.Generator[tuple[str, str], None, None]:
    for _ in range(len(event_list)):
        idx = random.randint(0, len(event_list) - 1)
        yield event_list.pop(idx)


if __name__ == "__main__":
    count = 1000
    events = gen_event(count)
    for i in range(count):
        try:
            name, action = next(events)
            print(f"Event {i}: Player {name} is {action}")
        except Exception as e:
            print(f"Oops... we had a {e}")
    count = 10
    event_list_obj = gen_event(count)
    event_list = [
        next(event_list_obj) for i in range(count)
    ]
    event_list_to_consume = consume_event(event_list)
    print(f"Built list of {count} events: {event_list}")
    for _ in range(count):
        try:
            print(f"Got event from list: {next(event_list_to_consume)}")
            print(f"Remains in list: {event_list}")
        except Exception as e:
            print(f"Oops... we had a {e}")

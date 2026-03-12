
import random

def generate_text(seed):

    with open("dataset/text.txt") as f:
        text = f.read()

    words = text.split()

    result = seed

    for i in range(5):

        result = result + " " + random.choice(words)

    return result
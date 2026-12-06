import requests 
import os 
from dotenv import load_dotenv

load_dotenv()

base = "https://adventofcode.com/2026/day/{}/input"

class AdventConfig():
    """ config port for advent of code """

    @staticmethod
    def get_input(day: int, url: string | None = None):
        cookie = os.getenv("COOKIE")
        if url is not None:
            r = requests.get(url, headers={'Cookie': cookie})
            return r
        if day:
            fullUrl = base.format(str(day))
            r = requests.get(fullUrl, headers={'Cookie': cookie})
            return r
        raise Exception("you did something wrong")







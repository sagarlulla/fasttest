from enum import Enum
import re

class regexs(Enum):
    WORD = re.compile(r"([a-zA-Z]+)", flags=re.ASCII|re.MULTILINE)
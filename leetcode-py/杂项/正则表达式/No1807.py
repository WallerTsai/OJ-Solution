from collections import defaultdict
import re
from typing import List


class Solution:
    def evaluate(self, s: str, knowledge: List[List[str]]) -> str:
        di = dict(knowledge)
        print(di)
        ans = re.sub(
            pattern=r'\((\w+)\)',
            repl=lambda x: di.get(x.group(1), '?'),
            string=s
        )
        return ans



class Solution:
    # 灵神
    def evaluate(self, s: str, knowledge: List[List[str]]) -> str:
        d = defaultdict(lambda: '?', knowledge)
        return s.replace('(', '{').replace(')', '}').format_map(d)
        
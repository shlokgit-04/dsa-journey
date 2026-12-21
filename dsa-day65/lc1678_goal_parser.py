# 1678. Goal Parser Interpretation - Accepted 105/105, 46 ms
class Solution:
    def interpret(self, command: str) -> str:
        return command.replace('()', 'o').replace('(al)', 'al')

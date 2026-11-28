class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        table = {' ': ' '}
        nxt = 0
        for c in key:
            if c not in table:
                table[c] = chr(97 + nxt)
                nxt += 1
        return "".join(table[c] for c in message)

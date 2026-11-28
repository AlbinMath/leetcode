class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        res = []
        for w in sentence.split(" "):
            if len(w) > 1 and w[0] == '$' and w[1:].isdigit():
                cents = int(w[1:]) * (100 - discount)
                res.append(f"${cents // 100}.{cents % 100:02d}")
            else:
                res.append(w)
        return " ".join(res)

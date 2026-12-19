class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = 0
        arr_len = len(digits)

        for i, digit in enumerate(digits):
            n = n + (10**(arr_len - (1 + i)) * digit)

        n += 1

        arr_list = list(map(lambda x: int(x), str(n)))
        return arr_list
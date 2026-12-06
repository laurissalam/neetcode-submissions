class Solution:
    def calPoints(self, ops: List[str]) -> int:
        outputs = []
        for op in ops:
            match op:
                case "C":
                    del outputs[-1]
                case "+":
                    outputs.append(int(outputs[-1])+int(outputs[-2]))
                case "D":
                    outputs.append(int(outputs[-1])*2)
                case _:
                    outputs.append(int(op))
        return sum(outputs)

                


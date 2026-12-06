class Solution:
    def calPoints(self, operations: List[str]) -> int:
        outputs = []
        for operation in operations:
            match operation:
                case "C":
                    del outputs[-1]
                case "+":
                    prev2 = outputs[-2]
                    outputs.append(int(outputs[-1])+int(outputs[-2]))
                case "D":
                    outputs.append(int(outputs[-1])*2)
                case _:
                    outputs.append(int(operation))
        return sum(outputs)

                


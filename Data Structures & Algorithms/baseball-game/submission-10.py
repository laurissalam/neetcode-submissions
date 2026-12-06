class Solution:
    def calPoints(self, operations: List[str]) -> int:
        outputs = []
        i = 0
        try:
            for operation in operations:
                match operation:
                    case "C":
                        del outputs[i-1]
                        i -= 1
                        continue
                    case "+":
                        prev2 = outputs[i-2] if i-2 > 0 else 0
                        outputs.append(int(outputs[i-1])+int(outputs[i-2]))
                    case "D":
                        outputs.append(int(outputs[i-1])*2)
                    case _:
                        outputs.append(int(operation))
                i += 1
        finally:
            print(i)
            print(outputs)
        return sum(outputs)

                


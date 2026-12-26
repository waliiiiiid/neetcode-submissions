class MinStack:

    def __init__(self):
        self.st=[]

    def push(self, val: int) -> None:
        self.st.append(val)

    def pop(self) -> None:
        if len(self.st)!=0:
            return self.st.pop()

    def top(self) -> int:
        if len(self.st)!=0:
            return self.st[-1]
    

    def getMin(self) -> int:
        if len(self.st)!=0:
            min=self.st[0]
            for i in self.st:
                if i < min:
                    min=i
            return min


class StockSpanner:

    def __init__(self):
        self.stack=[]
        

    def next(self, price: int) -> int:
        self.stack.append(price)
        count = 0
        i = len(self.stack) -1

        while self.stack and self.stack[i] <=price and i>=0:
            count+=1
            i=i-1
        
        return count
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)
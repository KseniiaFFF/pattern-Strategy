from collections import deque
from abc import ABC, abstractmethod
import time

def timer(func):
    def wrapper():
        func()
    return wrapper

@timer
def work_timer():
    sum(range(55555559))
    
class QueueState(ABC):
    @abstractmethod
    def action(self, queue, customer):
        pass

class AppendRight(QueueState):
    def action(self,queue, customer):
        work_timer()
        queue.append(customer)
        return (f'~ A new customer {customer} ~')
    
class InCafe(QueueState):
    def action(self, queue, customer):
        time.sleep(1)
        return (f'~ {customer} in a cafe ~' )   
    
class RemoveLeft(QueueState):
    def action(self, queue, customer):
        time.sleep(5)
        if queue:
            queue.popleft()
        return (f'~ {customer} has left ~')    

class Queue:
    def __init__(self):
        self.state = None

    def change(self, queue, customer):
        actions = [AppendRight(), InCafe(), RemoveLeft()]
        for action in actions:
            self.state = action
            self.act(queue, customer)

    def act(self, queue, customer):
        print(self.state.action(queue, customer))

queue = deque(maxlen=5)
customers = ['Anna', 'Ivan', 'Mariia', 'Pavlo', 'Goga', 'Romale']
q = Queue()
for customer in customers:
    q.change(queue, customer)
    print()

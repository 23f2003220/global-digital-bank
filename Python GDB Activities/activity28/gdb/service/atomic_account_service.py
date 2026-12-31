import threading
from gdb.service.account_service import AccountService

class AtomicAccountService(AccountService):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 📝 STEP 4: Initialize thread-safe atomic sequence counter
        self._counter = 1000
        self._lock = threading.Lock()

    def next_transaction_id(self) -> int:
        # 📝 STEP 4: Return atomically incremented transaction id
        with self._lock:
            self._counter +=1
            return self._counter
        
'''
race condition in the counter

get the counter 
update the counter

if 2 threads ask for the trancsaction id simultaneously:
    "implement the lock"


not to generate duplicate ids

atomic means individual

ex: commit, rollback, replace the file 

counter update without interfering the other one halfway when the return sequence is acting

    "we will use the lock"

* we are using threading.lock()
    not rlock()
    


'''
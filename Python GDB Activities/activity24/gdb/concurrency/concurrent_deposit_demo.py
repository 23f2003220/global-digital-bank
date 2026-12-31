import threading
from gdb.service.account_service import AccountService

class ConcurrentDepositDemo:
    @staticmethod
    def run_demo(service: AccountService, account_number: int, threads: int = 10, ops_per_thread: int = 100, amount: float = 100.0) -> float:
        # 📝 STEP 1: Create start_event barrier, spawn worker threads, trigger together, and join
        start_event = threading.Event()
        threads_list = []

        def worker() -> None:
            start_event.wait()
            for _ in range(ops_per_thread):
                service.deposit(account_number, amount)

        for _ in range(threads):
            t = threading.Thread(target=worker)
            threads_list.append(t)
            t.start()

        start_event.set()
        
        for t in threads_list:
            t.join()

        acc = service.get_account(account_number)

        return acc.get_balance() if acc else 0.0
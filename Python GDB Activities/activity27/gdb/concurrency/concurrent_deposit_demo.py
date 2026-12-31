import threading
from gdb.service.account_service import AccountService

class ConcurrentDepositDemo:
    @staticmethod
    def run_demo(service: AccountService, account_number: int, threads: int = 10, ops_per_thread: int = 100, amount: float = 100.0) -> float:
        # 📝 STEP 1: Create start_event barrier, spawn worker threads, trigger together, and join
        start_event = threading.Event()
        worker_threads = []
        errors = []

        def worker() -> None:
            start_event.wait()
            try:
                for _ in range(ops_per_thread):
                    service.deposit(account_number, amount)
            except Exception as exc:
                errors.append(exc)

        for _ in range(threads):
            thread = threading.Thread(target=worker)
            worker_threads.append(thread)
            thread.start()

        start_event.set()
        for thread in worker_threads:
            thread.join()

        if errors:
            raise errors[0]

        account = service.get_account(account_number)
        if account is None:
            raise ValueError(f"Account not found: {account_number}")
        return account.get_balance()

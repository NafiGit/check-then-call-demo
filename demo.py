"""Check-then-call race on a one-call quota, then the fix with a lock."""
import threading

WORKERS = 2


class Quota:
    def __init__(self, limit):
        self.remaining = limit
        self.calls = 0
        self.lock = threading.Lock()

    def call_api(self):  # stands in for a paid or one-time action
        self.remaining -= 1
        self.calls += 1


def unsafe(quota, barrier):
    if quota.remaining > 0:
        barrier.wait(timeout=5)  # force every worker to check before any calls
        quota.call_api()


def safe(quota, barrier):
    barrier.wait(timeout=5)  # start together, then contend for the lock
    with quota.lock:  # check and call form one critical section
        if quota.remaining > 0:
            quota.call_api()


def run(worker):
    quota = Quota(limit=1)
    barrier = threading.Barrier(WORKERS)
    threads = [threading.Thread(target=worker, args=(quota, barrier))
               for _ in range(WORKERS)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return quota.calls, quota.remaining


def main():
    for worker in (unsafe, safe):
        calls, remaining = run(worker)
        print(f"{worker.__name__:<6} limit=1 calls={calls} remaining={remaining}")


if __name__ == "__main__":
    main()

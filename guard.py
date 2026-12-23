"""Privacy policy with a monotonic clock. The policy never sees video."""
from dataclasses import dataclass


@dataclass
class Guard:
    automatic: bool
    last: float
    covered: bool = False
    failed: bool = False
    solo_since: float | None = None

    def fail(self):
        self.failed = self.covered = True
        self.solo_since = None

    def watchdog(self, now):
        if now - self.last >= 3:
            self.fail()

    def observe(self, faces, now):
        self.watchdog(now)
        if self.failed or now < self.last:
            return
        if now - self.last > 0.5:
            self.solo_since = None
        self.last = now
        if faces >= 2:
            self.covered = True
        if not self.automatic or not self.covered or faces != 1:
            self.solo_since = None
        elif self.solo_since is None:
            self.solo_since = now
        elif now - self.solo_since >= 2:
            self.covered = False
            self.solo_since = None

"""AlertConfig — value object pairing a threshold with a listener.

The article notes this doesn't need to be a full class in every language —
"a dataclass in Python" is exactly right.
"""

from dataclasses import dataclass

from alert_listener import AlertListener


@dataclass(frozen=True)
class AlertConfig:
    threshold: int
    listener: AlertListener

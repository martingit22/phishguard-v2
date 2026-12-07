"""
Email parsing service.
Will be implemented in Step 2.
"""

from email import message_from_string, message_from_bytes
from email.message import Message
from typing import Union


def parse_email(raw: Union[str, bytes]) -> Message:
    """
    Parse raw email content into an email.message.Message object.
    Accepts both string and bytes.
    """
    if isinstance(raw, bytes):
        return message_from_bytes(raw)
    return message_from_string(raw)


# Full implementation coming in the next development step.

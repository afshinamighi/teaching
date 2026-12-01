"""S20 · library — register a new library member."""
import logging

logger = logging.getLogger(__name__)


class Member:
    def __init__(self, member_id: int, name: str, email: str) -> None:
        self.member_id = member_id
        self.name = name
        self.email = email


class MemberRegistry:
    def __init__(self) -> None:
        self.members: dict[int, Member] = {}

    def register(self, member: Member) -> None:
        self.members[member.member_id] = member
        logger.info(
            "registered member %s (%s, %s)", member.member_id, member.name, member.email
        )

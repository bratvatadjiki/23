from enum import StrEnum


class UserRole(StrEnum):
    ADMIN = "admin"
    PSYCHOLOGIST = "psychologist"


class AccessStatus(StrEnum):
    ACTIVE = "active"
    EXPIRED = "expired"
    BLOCKED = "blocked"


class TestStatus(StrEnum):
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class QuestionType(StrEnum):
    TEXT = "text"
    TEXTAREA = "textarea"
    SINGLE_CHOICE = "single_choice"
    MULTIPLE_CHOICE = "multiple_choice"
    BOOLEAN = "boolean"
    NUMBER = "number"
    SLIDER = "slider"
    DATETIME = "datetime"
    RATING = "rating"
    COLOR_RANK = "color_rank"


class SubmissionStatus(StrEnum):
    STARTED = "started"
    SUBMITTED = "submitted"
    ABANDONED = "abandoned"

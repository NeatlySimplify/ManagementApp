# ruff: noqa: TRY003
from uuid import UUID

from pydantic import BaseModel, EmailStr


class BankAccountUpdate(BaseModel):
    id: UUID
    bank_name: str | None = None
    account_name: str | None = None
    type_tag: str | None = None
    notes: dict[str, str | int | float] | None = None
    ignore_on_totals: bool | None = None


class BankAccountCreate(BaseModel):
    bank_name: str
    account_name: str
    type_tag: str | None = None
    balance: str
    notes: dict[str, str | int | float] | None = None
    ignore_on_totals: bool = False


class SettingsCreate(BaseModel):
    default_bank_account: UUID
    record_title: str
    movement_title: str
    entity_title: str


class UserUpdate(BaseModel):
    email: EmailStr | None
    password: str | None
    old_password: str | None
    name: str | None


class SettingsUpdate(BaseModel):
    id: UUID
    default_bank_account: UUID | None = None
    record_title: str | None = None
    movement_title: str | None = None
    entity_title: str | None = None
    account_types: list[str] | None = None
    entity_types: list[str] | None = None
    entity_document_types: list[str] | None = None
    contact_number_types: list[str] | None = None
    record_types: list[str] | None = None
    record_status: list[str] | None = None
    movement_income_types: list[str] | None = None
    movement_expense_types: list[str] | None = None
    scheduler_types: list[str] | None = None
    movement_cycle_types: list[str] | None = None

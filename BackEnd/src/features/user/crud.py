import json
from dataclasses import asdict
from uuid import UUID

from src.dependencies import db
from src.queries.user import (
    CreateBankAccount_async_edgeql,
    CreateSettings_async_edgeql,
    DeleteBankAccount_async_edgeql,
    GetAccountData_async_edgeql,
    GetBankAccount_async_edgeql,
    GetIndividualData_async_edgeql,
    GetUserAuth_async_edgeql,
    UpdateBankAccount_async_edgeql,
    UpdateSettings_async_edgeql,
    DeleteUser_async_edgeql,
    UpdateFirstAccess_async_edgeql,
    UpdateUser_async_edgeql,
    GetUserAuth_async_edgeql
)


@db.handle_database_errors
async def createBankAccount(
        db,
        bank_name: str,
        account_name: str,
        balance: str,
        details: dict[str, str | int | float] | None,
        type_tag: str | None,
        ignore: bool,
    ) -> dict | None:

    result = await CreateBankAccount_async_edgeql.CreateBankAccount(
        db,
        bank_name=bank_name,
        account_name=account_name,
        balance=balance,
        ignore_on_totals=ignore,
        type=type_tag,
        notes=json.dumps(details) if details is not None else None,
    )
    if result is not None:
        result = asdict(result)
    return result


@db.handle_database_errors
async def updateUser(
    name: str|None,
    email: str|None,
    password: str|None,
    old_password: str | None,
    db
    ):
    if password is not None:
        from src.dependencies.pw_hash import verify_password, hash_password


        getauth = await GetUserAuth_async_edgeql.GetUserAuth(db, email=email)
        hash_pw = hash_password(password)
        verify = verify_password(old_password, getauth.password)
        if verify:
            return await UpdateUser_async_edgeql.UpdateUser(
                db,
                name=name,
                password=hash_pw,
            )

        return "Antiga senha incorreta"
    return await UpdateUser_async_edgeql.UpdateUser(
        db,
        name=name,
    )



@db.handle_database_errors
async def deleteBankAccount(
        db,
        user: UUID,
        bank_id: UUID,
    ) -> DeleteBankAccount_async_edgeql.DeleteBankAccountResult | None:
    return await DeleteBankAccount_async_edgeql.DeleteBankAccount(
        db,
        account=bank_id
    )


@db.handle_database_errors
async def getBankAccount(
        db,
        bank_id:UUID,
    ) -> dict | None:
    result: GetBankAccount_async_edgeql.GetBankAccountResult | None = (
        await GetBankAccount_async_edgeql.GetBankAccount(db, bank_account=bank_id)
    )
    if result is None:
        return None
    result_dict = asdict(result)
    if result_dict["notes"] is not None:
        result_dict["notes"] = json.loads(result_dict["notes"])
    return result_dict


@db.handle_database_errors
async def updateBankAccount(
        db,
        bank_account: UUID,
        bank_name: str | None,
        account_name: str | None,
        type_tag: str | None,
        details: dict[str, str | int | float] | None,
        ignore: bool | None,
    ) -> dict | None:
    result = await UpdateBankAccount_async_edgeql.UpdateBankAccount(
        db,
        bank_account=bank_account,
        bank_name=bank_name,
        type=type_tag,
        account_name=account_name,
        ignore_on_totals=ignore,
        notes=json.dumps(details) if details is not None else None
    )
    if result is not None:
        result = asdict(result)
    return result


@db.handle_database_errors
async def getData(
        db,
        role: str,
    ) -> dict | None:
    if role == "is_account":
        result = await GetAccountData_async_edgeql.GetAccountData(db)
    else:
        result = await GetIndividualData_async_edgeql.GetIndividualData(db)
    if result is not None:
        result = asdict(result)

    return result



@db.handle_database_errors
async def createSettings(
        db,
        record_title: str,
        movement_title: str,
        entity_title: str,
        bank_account: UUID,
        user: UUID,
    ) -> CreateSettings_async_edgeql.CreateSettingsResult | None:
    await UpdateFirstAccess_async_edgeql.UpdateFirstAccess(db)
    return await CreateSettings_async_edgeql.CreateSettings(
        db,
        bank_account=bank_account,
        record_title=record_title,
        movement_title=movement_title,
        entity_title=entity_title,
    )


@db.handle_database_errors
async def updateSettings(
        db,
        bank_account: UUID | None,
        record_title: str | None,
        movement_title: str | None,
        entity_title: str | None,
        account_types: list[str] | None,
        entity_types: list[str] | None,
        entity_id_types: list[str] | None,
        contact_number_types: list[str] | None,
        record_types: list[str] | None,
        record_status: list[str] | None,
        movement_income_types: list[str] | None,
        movement_expense_types: list[str] | None,
        scheduler_types: list[str] | None,
        movement_cycle_types: list[str] | None,
    ) -> UpdateSettings_async_edgeql.UpdateSettingsResult | None:
    return await UpdateSettings_async_edgeql.UpdateSettings(
        db,
        bank_account=bank_account,
        record_title=record_title,
        movement_title=movement_title,
        entity_title=entity_title,
        account_types=account_types,
        entity_types=entity_types,
        entity_document_types=entity_id_types,
        contact_number_types=contact_number_types,
        record_types=record_types,
        record_status=record_status,
        movement_income_types=movement_income_types,
        movement_expense_types=movement_expense_types,
        scheduler_types=scheduler_types,
        movement_cycle_types=movement_cycle_types,
    )


@db.handle_database_errors
async def deleteUser(db):
    return await DeleteUser_async_edgeql.DeleteUser(db)

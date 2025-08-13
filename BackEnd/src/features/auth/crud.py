from dataclasses import asdict
from uuid import UUID, uuid4

from src.dependencies import db
from src.dependencies.pw_hash import verify_password, hash_password
from src.queries.user import (
    CreateUser_async_edgeql,
    GetUserAuth_async_edgeql,
    UpdateUser_async_edgeql
)
from src.settings import get_settings

setting = get_settings()

@db.handle_database_errors
async def loginUser(
    db,
    email: str,
    password: str,
) -> tuple[dict[str, str | None], bool] | tuple[None, None]:
    result: GetUserAuth_async_edgeql.GetUserAuthResult | None = (
        await GetUserAuth_async_edgeql.GetUserAuth(executor=db, email=email)
    )
    if result is None:
        return None, None
    result_dict = asdict(result)
    return result_dict, verify_password(password, result_dict.get('password'))


@db.handle_database_errors
async def createUser(
    db,
    email: str,
    type_insert: str,
    password: str,
    name: str,
    token: UUID,
) -> CreateUser_async_edgeql.CreateUserResult | None:
    hash_pw = hash_password(password)
    return await CreateUser_async_edgeql.CreateUser(
        executor=db,
        name=name,
        email=email,
        password=hash_pw,
        refreshe_token=token,
        type_insert=type_insert
    )

@db.handle_database_errors
async def updateUser(
    password: str,
    db
    ):
    new_token = uuid4()
    hash_pw = hash_password(password)
    return await UpdateUser_async_edgeql.UpdateUser(
        db,
        password=hash_pw,
        use_token=False,
        reset_password=new_token
    )

@db.handle_database_errors
async def loginWithToken(
    db,
    email: str,
    token: UUID,
) -> tuple[bool, dict] | tuple[None, None]:
    result: GetUserAuth_async_edgeql.GetUserAuthResult | None = (
        await GetUserAuth_async_edgeql.GetUserAuth(
            executor=db,
            email=email
        )
    )
    if result is None:
        return None, None
    result_dict = asdict(result)
    return result.reset_password == token, result_dict


@db.handle_database_errors
async def getToken(
    db,
    email: str,
) -> None | bool:
    from src.dependencies.email import email as sender
    result: GetUserToken_async_edgeql.GetUserTokenResult | None = (
        await GetUserToken_async_edgeql.GetUserToken(
            db,
            email=email
        )
    )
    print(result)
    if result is None:
        return None
    sender.send_email(email, result.refresh_token)
    return True

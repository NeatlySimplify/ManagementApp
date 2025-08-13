# pyright: reportArgumentType=false
from fastapi import APIRouter, Depends, HTTPException, Request, Response
from fastapi.responses import JSONResponse
import traceback

from src.dependencies.auth import create_token, decode_token, extract_token, get_current_user
from src.dependencies.db import get_gel_client
from src.features.auth.crud import createUser, loginUser, getToken, loginWithToken
from src.features.auth.schema import Login, Register, LoginOnToken, Email
from src.settings import get_settings

authRoute = APIRouter(
    prefix="/api/auth"
)
setting = get_settings()
USER = {'user_id':setting.admin}

@authRoute.post("/login")
async def login(
    request: Request,
    login: Login,
    response: Response,
    db=Depends(get_gel_client)
):
    db = db.with_globals(USER)
    result, comparisson = await loginUser(db, login.email, login.password)

    if result is None or not comparisson:
        raise HTTPException(
            status_code=401,
            detail="User doesn't exist or password doesn't match."
        )

    # Gera os tokens
    a_token = create_token(result["id"], result["tag_type"], "access")
    r_token = create_token(result["id"], result["tag_type"], "refresh")

    # Seta os cookies no `response` original
    response.set_cookie("access_token", a_token, httponly=False, samesite="lax")
    response.set_cookie("refresh_token", r_token, httponly=False, samesite="lax")

    # Retorna o dicionário (FastAPI converte para JSON automaticamente)
    return {
        "status": "success",
        "first_access": result.get("first_access"),
    }


@authRoute.get("/logout", response_class=JSONResponse)
async def logout(
    request: Request,
    user=Depends(get_current_user)
):
    response = JSONResponse(content={"status": "success"})
    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")
    return response


@authRoute.post("/register", response_class=JSONResponse)
async def register(
    request: Request,
    register: Register,
    db=Depends(get_gel_client)
):
    await createUser(
        db,
        register.email,
        register.type_tag,
        register.password,
        register.name,
        register.token)
    return {
        "status": "success"
    }

@authRoute.get("/refresh", response_class=JSONResponse)
async def refresh_jwt(
    request: Request,
    response: Response
):
    refresh_token = extract_token(request, "refresh_token")
    user_id, role = decode_token(refresh_token, expected_type="refresh")
    new_access_token = create_token(user_id, role)
    response.set_cookie("access_token", new_access_token)
    return {
        "status": "success"
    }


@authRoute.post("/forgot_password", response_class=JSONResponse)
async def forgot_password(
    request: Request,
    data: Email,
    db=Depends(get_gel_client)
):
    db = db.with_globals(USER)
    result = await getToken(db, data.email)
    if result is None:
        raise HTTPException(
            status_code=401,
            detail=f"There is no user {data.email} registered"
        )
    return {
        "status": "success"
    }


@authRoute.post("/login_token", response_class=JSONResponse)
async def loginOnToken(
    request: Request,
    login: LoginOnToken,
    response: Response,
    db=Depends(get_gel_client)
):
    db = db.with_globals(USER)
    comparisson, result = await loginWithToken(db, login.email, login.token)
    if result is None or not comparisson:
        raise HTTPException(
            status_code=404,
            detail="User doesn't exist or token doesn't match."
        )
    a_token = create_token(result["id"], result["tag_type"], "access")
    r_token = create_token(result["id"], result["tag_type"], "refresh")
    user_data = {
        "name": result["name"],
        "email": result["email"],
        "first_access": result["first_access"]
    }

    response = JSONResponse(content={"status": "success", "response": user_data})
    response.set_cookie("access_token", a_token)
    response.set_cookie("refresh_token", r_token)
    return {
        "status": "success"
    }

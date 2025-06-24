from http import HTTPStatus
from typing import Any, Optional, Dict
from my_codegen.http_clients.api_client import ApiClient, log_step
from http_clients.our_fancy_api.models import (
    PatchedUserUpdate,
    User,
    UserAuthResponse,
    UserCommentToken,
    UserSignIn,
    UserSignUp,
    UserUpdate,
)


class Users(ApiClient):
    _service = ""

    @log_step("")
    def usersmeretrieve(
        self,
        params: Optional[Dict[str, Any]] = None,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> User:

        path = f"/api/v1/users/me/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return User(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("")
    def usersmepartialupdate(
        self, payload: PatchedUserUpdate, status: HTTPStatus = HTTPStatus.OK
    ) -> UserUpdate:

        path = f"/api/v1/users/me/"
        r_json = self._patch(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return UserUpdate(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("")
    def usersmedestroy(
        self, payload: Optional[Any] = None, status: HTTPStatus = HTTPStatus.NO_CONTENT
    ) -> Any:

        path = f"/api/v1/users/me/"
        r_json = self._delete(path=self._service + path, expected_status=status)

        return r_json

    @log_step("Get user cackle auth key")
    def usersmecommentauthretrieve(
        self,
        params: Optional[Dict[str, Any]] = None,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> UserCommentToken:

        path = f"/api/v1/users/me/comment-auth/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return UserCommentToken(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("User sign in or sign up.")
    def userssignincreate(
        self, payload: UserSignIn, status: HTTPStatus = HTTPStatus.OK
    ) -> UserAuthResponse:

        path = f"/api/v1/users/sign-in/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return UserAuthResponse(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("User sign up.")
    def userssignupcreate(
        self, payload: UserSignUp, status: HTTPStatus = HTTPStatus.OK
    ) -> UserAuthResponse:

        path = f"/api/v1/users/sign-up/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return UserAuthResponse(**r_json) if status == HTTPStatus.OK else r_json

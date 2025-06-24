from http import HTTPStatus
from typing import Any, Optional, List, Dict
from my_codegen.http_clients.api_client import ApiClient, log_step
from http_clients.our_fancy_api.models import (
    ResponseTokenObtainByPhoneCode,
    TokenObtainByPhoneCode,
    TokenObtainPair,
    TokenRefresh,
)


class Auth(ApiClient):
    _service = ""

    @log_step("Obtain access & refresh tokens by user ID.")
    def authtokenasretrieve(
            self,
            userId: str,
            params: Optional[Dict[str, Any]] = None,
            status: HTTPStatus = HTTPStatus.OK,
    ) -> ResponseTokenObtainByPhoneCode:
        path = f"/api/v1/auth/token/as/{userId}/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return (
            ResponseTokenObtainByPhoneCode(**r_json)
            if status == HTTPStatus.OK
            else r_json
        )

    @log_step(
        "Takes a set of user credentials and returns an access and refresh JSON web token pair to prove the authentication of those credentials."
    )
    def authtokenobtainbypasswordcreate(
            self, payload: TokenObtainPair, status: HTTPStatus = HTTPStatus.OK
    ) -> TokenObtainPair:
        path = f"/api/v1/auth/token/obtain-by-password/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return TokenObtainPair(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("Obtain access & refresh tokens by phone + SMS code.")
    def authtokenobtainbysmscodecreate(
            self, payload: TokenObtainByPhoneCode, status: HTTPStatus = HTTPStatus.OK
    ) -> ResponseTokenObtainByPhoneCode:
        path = f"/api/v1/auth/token/obtain-by-sms-code/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return (
            ResponseTokenObtainByPhoneCode(**r_json)
            if status == HTTPStatus.OK
            else r_json
        )

    @log_step(
        "Takes a refresh type JSON web token and returns an access type JSON webtoken if the refresh token is valid."
    )
    def authtokenrefreshcreate(
            self, payload: TokenRefresh, status: HTTPStatus = HTTPStatus.OK
    ) -> TokenRefresh:
        path = f"/api/v1/auth/token/refresh/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return TokenRefresh(**r_json) if status == HTTPStatus.OK else r_json

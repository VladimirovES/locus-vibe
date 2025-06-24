from http import HTTPStatus
from typing import Any, Optional, Dict
from my_codegen.http_clients.api_client import ApiClient, log_step
from http_clients.our_fancy_api.models import (
    PaginatedVibeListList,
    PatchedVibeUpdate,
    VibeAttachContent,
    VibeCreate,
    VibeInviteRespond,
    VibeInviteUser,
    VibeLeave,
    VibeRetrieve,
    VibeShort,
    VibeUpdate,
)


class Vibes(ApiClient):
    _service = ""

    @log_step("ViewSet for managing Vibes.")
    def vibeslist(
        self,
        params: Optional[Dict[str, Any]] = None,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> PaginatedVibeListList:

        path = f"/api/v1/vibes/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return PaginatedVibeListList(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("ViewSet for managing Vibes.")
    def vibescreate(
        self, payload: VibeCreate, status: HTTPStatus = HTTPStatus.CREATED
    ) -> VibeCreate:

        path = f"/api/v1/vibes/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return VibeCreate(**r_json) if status == HTTPStatus.CREATED else r_json

    @log_step("ViewSet for managing Vibes.")
    def vibesretrieve(
        self,
        id: str,
        params: Optional[Dict[str, Any]] = None,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> VibeRetrieve:

        path = f"/api/v1/vibes/{id}/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return VibeRetrieve(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("ViewSet for managing Vibes.")
    def vibesupdate(
        self, id: str, payload: VibeUpdate, status: HTTPStatus = HTTPStatus.OK
    ) -> VibeUpdate:

        path = f"/api/v1/vibes/{id}/"
        r_json = self._put(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return VibeUpdate(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("ViewSet for managing Vibes.")
    def vibespartialupdate(
        self, id: str, payload: PatchedVibeUpdate, status: HTTPStatus = HTTPStatus.OK
    ) -> VibeUpdate:

        path = f"/api/v1/vibes/{id}/"
        r_json = self._patch(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return VibeUpdate(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("Delete a vibe.")
    def vibesdestroy(
        self,
        id: str,
        payload: Optional[Any] = None,
        status: HTTPStatus = HTTPStatus.NO_CONTENT,
    ) -> Any:

        path = f"/api/v1/vibes/{id}/"
        r_json = self._delete(path=self._service + path, expected_status=status)

        return r_json

    @log_step("Attach one or multiple content files to a vibe.")
    def vibesattachcreate(
        self,
        id: str,
        pk: str,
        payload: VibeAttachContent,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> Any:

        path = f"/api/v1/vibes/{id}/attach/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return r_json

    @log_step("Accept a vibe invite.")
    def vibesactionsacceptinvitecreate(
        self, payload: VibeInviteRespond, status: HTTPStatus = HTTPStatus.NO_CONTENT
    ) -> Any:

        path = f"/api/v1/vibes/actions/accept-invite/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return r_json

    @log_step("Invite a user to a vibe. Only the creator can invite.")
    def vibesactionsinviteusercreate(
        self, payload: VibeInviteUser, status: HTTPStatus = HTTPStatus.OK
    ) -> Any:

        path = f"/api/v1/vibes/actions/invite-user/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return r_json

    @log_step("Join a vibe by invite link using join code.")
    def vibesactionsjoincoderetrieve(
        self,
        code: str,
        params: Optional[Dict[str, Any]] = None,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> VibeShort:

        path = f"/api/v1/vibes/actions/join-code/{code}/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return VibeShort(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("Leave a vibe. Creator cannot leave their own vibe.")
    def vibesactionsleavecreate(
        self, payload: VibeLeave, status: HTTPStatus = HTTPStatus.NO_CONTENT
    ) -> Any:

        path = f"/api/v1/vibes/actions/leave/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return r_json

    @log_step("Reject a vibe invite.")
    def vibesactionsrejectinvitecreate(
        self, payload: VibeInviteRespond, status: HTTPStatus = HTTPStatus.NO_CONTENT
    ) -> Any:

        path = f"/api/v1/vibes/actions/reject-invite/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return r_json

    @log_step("Retrieve vibes created by the authenticated user.")
    def vibesmylist(
        self,
        params: Optional[Dict[str, Any]] = None,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> PaginatedVibeListList:

        path = f"/api/v1/vibes/my/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return PaginatedVibeListList(**r_json) if status == HTTPStatus.OK else r_json

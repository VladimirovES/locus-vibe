from http import HTTPStatus
from typing import Any, Optional, Dict
from my_codegen.http_clients.api_client import ApiClient, log_step
from http_clients.our_fancy_api.models import (
    NotificationMarkReadRequest,
    NotificationSettings,
    PaginatedNotificationList,
    PatchedNotificationSettings,
)


class Notifications(ApiClient):
    _service = ""

    @log_step("Get all user notifications (optionally filtered by type).")
    def notificationslist(
        self,
        params: Optional[Dict[str, Any]] = None,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> PaginatedNotificationList:

        path = f"/api/v1/notifications/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return (
            PaginatedNotificationList(**r_json) if status == HTTPStatus.OK else r_json
        )

    @log_step("Delete a specific notification by ID.")
    def notificationsdestroy(
        self,
        id: str,
        payload: Optional[Any] = None,
        status: HTTPStatus = HTTPStatus.NO_CONTENT,
    ) -> Any:

        path = f"/api/v1/notifications/{id}/"
        r_json = self._delete(path=self._service + path, expected_status=status)

        return r_json

    @log_step("Mark a specific notification as read.")
    def marknotificationasread(
        self,
        id: str,
        payload: Optional[Any] = None,
        status: HTTPStatus = HTTPStatus.NO_CONTENT,
    ) -> Any:

        path = f"/api/v1/notifications/{id}/mark-read/"
        r_json = self._post(path=self._service + path, expected_status=status)

        return r_json

    @log_step("Delete all user notifications.")
    def notificationsdeletealldestroy(
        self, payload: Optional[Any] = None, status: HTTPStatus = HTTPStatus.NO_CONTENT
    ) -> Any:

        path = f"/api/v1/notifications/delete-all/"
        r_json = self._delete(path=self._service + path, expected_status=status)

        return r_json

    @log_step("Mark all or selected notifications as read by IDs or type.")
    def markallnotificationsasread(
        self,
        payload: NotificationMarkReadRequest,
        status: HTTPStatus = HTTPStatus.NO_CONTENT,
    ) -> Any:

        path = f"/api/v1/notifications/mark-read/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return r_json

    @log_step("Get or update notification settings for the authenticated user.")
    def notificationssettingsretrieve(
        self,
        params: Optional[Dict[str, Any]] = None,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> NotificationSettings:

        path = f"/api/v1/notifications/settings/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return NotificationSettings(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("Get or update notification settings for the authenticated user.")
    def notificationssettingspartialupdate(
        self, payload: PatchedNotificationSettings, status: HTTPStatus = HTTPStatus.OK
    ) -> NotificationSettings:

        path = f"/api/v1/notifications/settings/"
        r_json = self._patch(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return NotificationSettings(**r_json) if status == HTTPStatus.OK else r_json

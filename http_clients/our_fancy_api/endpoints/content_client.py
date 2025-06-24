from http import HTTPStatus
from typing import Any, Optional, Dict
from my_codegen.http_clients.api_client import ApiClient, log_step
from http_clients.our_fancy_api.models import (
    ContentFileBulkDelete,
    ContentFileBulkUpload,
    ContentFileRetrieve,
    ContentFileUpload,
    PaginatedContentFileRetrieveList,
    PatchedContentFileUpdate,
)


class Content(ApiClient):
    _service = ""

    @log_step("Return detail-serialized created instance")
    def contentlist(
        self,
        params: Optional[Dict[str, Any]] = None,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> PaginatedContentFileRetrieveList:

        path = f"/api/v1/content/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return (
            PaginatedContentFileRetrieveList(**r_json)
            if status == HTTPStatus.OK
            else r_json
        )

    @log_step("Return detail-serialized created instance")
    def contentcreate(
        self, payload: ContentFileUpload, status: HTTPStatus = HTTPStatus.CREATED
    ) -> ContentFileUpload:

        path = f"/api/v1/content/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return ContentFileUpload(**r_json) if status == HTTPStatus.CREATED else r_json

    @log_step("Return detail-serialized created instance")
    def contentretrieve(
        self,
        id: str,
        params: Optional[Dict[str, Any]] = None,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> ContentFileRetrieve:

        path = f"/api/v1/content/{id}/"
        r_json = self._get(
            path=self._service + path, params=params, expected_status=status
        )

        return ContentFileRetrieve(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("Return detail-serialized created instance")
    def contentupdate(
        self, id: str, payload: ContentFileRetrieve, status: HTTPStatus = HTTPStatus.OK
    ) -> ContentFileRetrieve:

        path = f"/api/v1/content/{id}/"
        r_json = self._put(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return ContentFileRetrieve(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("Return detail-serialized created instance")
    def contentpartialupdate(
        self,
        id: str,
        pk: str,
        payload: PatchedContentFileUpdate,
        status: HTTPStatus = HTTPStatus.OK,
    ) -> ContentFileRetrieve:

        path = f"/api/v1/content/{id}/"
        r_json = self._patch(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return ContentFileRetrieve(**r_json) if status == HTTPStatus.OK else r_json

    @log_step("Return detail-serialized created instance")
    def contentdestroy(
        self,
        id: str,
        pk: str,
        payload: Optional[Any] = None,
        status: HTTPStatus = HTTPStatus.NO_CONTENT,
    ) -> Any:

        path = f"/api/v1/content/{id}/"
        r_json = self._delete(path=self._service + path, expected_status=status)

        return r_json

    @log_step("Return detail-serialized created instance")
    def contentbulkdeletecreate(
        self, payload: ContentFileBulkDelete, status: HTTPStatus = HTTPStatus.OK
    ) -> Any:

        path = f"/api/v1/content/bulk-delete/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return r_json

    @log_step("Return detail-serialized created instance")
    def contentbulkuploadcreate(
        self, payload: ContentFileBulkUpload, status: HTTPStatus = HTTPStatus.OK
    ) -> PaginatedContentFileRetrieveList:

        path = f"/api/v1/content/bulk-upload/"
        r_json = self._post(
            path=self._service + path,
            payload=payload.dict() if payload else None,
            expected_status=status,
        )

        return (
            PaginatedContentFileRetrieveList(**r_json)
            if status == HTTPStatus.OK
            else r_json
        )

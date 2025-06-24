import os

from locust import task

from config import fake
from tasks.SC.data import TestData
from tasks.SC.base_user import BaseUserSC
from http_clients.cde.models import (
    CreateFolderRequest,
    GenerateFileUploadLinkRequestSchema,
    CreateEntityRequestSchema,
    MimeType,
    CreateIssueRequestSchema,
)
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData
from my_codegen.http_clients.api_client import StorageS3


class Issues(BaseUserSC):

    def on_start(self):
        super().on_start()
        payload = [GenerateData(CreateFolderRequest).fill_required().build()]
        self.folder = self.cde.folders.create_folders(
            project_oid=self.environment.project_oid, payload=payload
        )
        current_dir = os.path.dirname(os.path.abspath(__file__))
        static_file = os.path.join(current_dir, "../../../static", "file.pdf")

        file_names = [f"{fake.file_name()}_{i}.pdf" for i in range(1)]

        files_payload = [
            GenerateFileUploadLinkRequestSchema(filename=name) for name in file_names
        ]

        files = self.cde.entities.generate_upload_urls(
            payload=files_payload, project_oid=self.environment.project_oid
        )
        converted_files = []
        for file in files:
            StorageS3(file.url, session=self.client).upload(file_path=static_file)
            converted_file = file.model_copy(
                update={"mime_type": MimeType(root=file.mime_type)}
            )
            converted_files.append(converted_file)

        payload = [
            GenerateData(CreateEntityRequestSchema)
            .set_field(
                files=converted_files,
                type="pdf",
                folder_oid=self.folder[0].oid,
            )
            .fill_required()
            .build()
        ]

        self.entity = self.cde.entities.create_entities(
            payload=payload, project_oid=self.environment.project_oid
        )

    @task
    def create_issue(self):
        payload = (
            GenerateData(CreateIssueRequestSchema)
            .fill_required()
            .set_field(
                assignee_oid=TestData.second_user_oid,
                files=[],
            )
            .build()
        )
        self.cde.issues.create_issue(
            entity_version_oid=self.entity[0].current_version.oid,
            project_oid=self.environment.project_oid,
            payload=payload,
        )

import os
import time

from locust import task

from config import fake
from tasks.SC.base_user import BaseUserSC
from http_clients.cde.models import (
    CreateFolderRequest,
    GenerateFileUploadLinkRequestSchema,
    CreateEntityRequestSchema,
    MimeType,
    BlockFolderRequest,
)
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData
from my_codegen.http_clients.api_client import StorageS3


class UploadDocument(BaseUserSC):
    def on_start(self):
        super().on_start()
        payload = [GenerateData(CreateFolderRequest).fill_required().build()]
        self.folder = self.cde.folders.create_folders(
            project_oid=self.environment.project_oid, payload=payload
        )

    @task
    def upload_files(self):
        self.cde.folders.get_folder_by_oid(
            project_oid=self.environment.project_oid, folder_oid=self.folder[0].oid
        )
        time.sleep(2)

        self.cde.accesssetting.get_access_permissions_for_folder(
            project_oid=self.environment.project_oid, folder_oid=self.folder[0].oid
        )
        self.cde.folders.check_block_folders(
            project_oid=self.environment.project_oid,
            params={"folder_oids": [self.folder[0].oid]},
        )
        current_dir = os.path.dirname(os.path.abspath(__file__))
        static_file = os.path.join(current_dir, "../../../static", "file.pdf")

        file_names = [f"load_test_{fake.file_name()}_{i}.pdf" for i in range(10)]

        files_payload = [
            GenerateFileUploadLinkRequestSchema(filename=name) for name in file_names
        ]

        time.sleep(4)

        files = self.cde.entities.generate_upload_urls(
            payload=files_payload, project_oid=self.environment.project_oid
        )
        converted_files = []
        for file in files:
            StorageS3(file.url).upload(file_path=static_file)
            converted_file = file.copy(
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

        self.cde.entities.create_entities(
            payload=payload, project_oid=self.environment.project_oid
        )

        payload = [BlockFolderRequest(oid=self.folder[0].oid)]
        self.cde.folders.unblock_folders(
            project_oid=self.environment.project_oid, payload=payload
        )

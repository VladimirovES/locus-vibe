import os
import time
from http import HTTPStatus
import faker

from locust import task

from config import fake
from tasks.SC.base_user import BaseUserSC
from http_clients.cde.models import (
    CreateFolderRequest,
    GenerateFileUploadLinkRequestSchema,
    CreateEntityRequestSchema,
    MimeType,
    CheckContentRequestSchema,
    CheckFileSchema,
    EntityVersionRequestSchema,
    FileRequestSchema,
)
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData
from my_codegen.http_clients.api_client import StorageS3


class AddedVersionEntity(BaseUserSC):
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
        )[0]

    @task
    def added_new_version(self):
        # self.cde.entities.get_entity_block(
        #     entity_oid=self.entity.oid,
        #     project_oid=self.environment.project_oid,
        #     status=HTTPStatus.NO_CONTENT,
        # )
        time.sleep(1)
        self.cde.entities.block_entity(
            entity_oid=self.entity.oid, project_oid=self.environment.project_oid
        )

        time.sleep(2)
        self.cde.entities.check_content(
            entity_oid=self.entity.oid,
            project_oid=self.environment.project_oid,
            payload=CheckContentRequestSchema(
                name="yo",
                type="pdf",
                version_number="2.0",
                files=[
                    CheckFileSchema(
                        filename="file_name", name="some_name", extension="pdf"
                    )
                ],
            ),
        )

        file_names = [f"{fake.file_name()}_{i}.pdf" for i in range(1)]
        files_payload = [
            GenerateFileUploadLinkRequestSchema(filename=name) for name in file_names
        ]


        time.sleep(3)

        files = self.cde.entities.generate_upload_urls(
            payload=files_payload, project_oid=self.environment.project_oid
        )

        current_dir = os.path.dirname(os.path.abspath(__file__))
        static_file = os.path.join(current_dir, "../../../static", "file.pdf")

        StorageS3(files[0].url, session=self.client).upload(file_path=static_file)

        self.cde.entities.block_entity(
            entity_oid=self.entity.oid, project_oid=self.environment.project_oid
        )

        self.cde.entities.continue_block_entity(
            entity_oid=self.entity.oid, project_oid=self.environment.project_oid
        )

        payload = EntityVersionRequestSchema(
            is_changes=False,
            comment="some_comment",
            files=[FileRequestSchema(**files[0].model_dump(exclude={"url"}))],
        )

        time.sleep(3)

        self.cde.entities.create_entity_new_version(
            entity_oid=self.entity.oid,
            project_oid=self.environment.project_oid,
            payload=payload,
        )

        self.cde.entities.unblock_entity(
            entity_oid=self.entity.oid, project_oid=self.environment.project_oid
        )

import os
import glob

from locust import task

from config import fake
from tasks.SC.base_user import BaseUserSC
from http_clients.cde.models import (
    CreateFolderRequest,
    GenerateFileUploadLinkRequestSchema,
    CreateEntityRequestSchema,
    MimeType,
)
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData
from my_codegen.http_clients.api_client import StorageS3


class ViewModel(BaseUserSC):
    def on_start(self):
        super().on_start()
        self.root_folder = self.cde.folders.create_folders(
            project_oid=self.environment.project_oid,
            payload=[GenerateData(CreateFolderRequest).fill_required().build()],
        )
        self.folder = self.cde.folders.create_folders(
            project_oid=self.environment.project_oid,
            payload=[
                GenerateData(CreateFolderRequest)
                .fill_required()
                .set_field(parent_folder_oid=self.root_folder[0].oid)
                .build()
            ],
        )
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.bim_model_dir = os.path.join(current_dir, "../../../static/bim_model")
        bim_files = glob.glob(os.path.join(self.bim_model_dir, "*"))

        files_payload = [
            GenerateFileUploadLinkRequestSchema(filename=os.path.basename(file))
            for file in bim_files
        ]

        files = self.cde.entities.generate_upload_urls(
            payload=files_payload, project_oid=self.environment.project_oid
        )
        converted_files = []
        for i, file in enumerate(files):
            StorageS3(file.url).upload(file_path=bim_files[i])
            converted_file = file.model_copy(
                update={"mime_type": MimeType(root="application/json")}
            )
            converted_files.append(converted_file)
        payload = [
            GenerateData(CreateEntityRequestSchema)
            .set_field(
                files=converted_files,
                type="model",
                folder_oid=self.folder[0].oid,
                name=f"model_{fake.name()}",
            )
            .fill_required()
            .build()
        ]
        self.entity = self.cde.entities.create_entities(
            payload=payload, project_oid=self.environment.project_oid
        )

    @task
    def view_model(self):
        self.cde.accesssetting.get_access_permissions_for_folder(
            project_oid=self.environment.project_oid, folder_oid=self.folder[0].oid
        )
        self.cde.folders.check_block_folders(
            project_oid=self.environment.project_oid,
            params={"folder_oids": [self.folder[0].oid]},
        )

        versions = self.cde.entities.get_entity_versions(
            entity_oid=self.entity[0].oid, project_oid=self.environment.project_oid
        )
        self.cde.entities.get_entity(
            entity_oid=self.entity[0].oid,
            project_oid=self.environment.project_oid,
            params={"version_oid": versions[0].oid},
        )
        file = self.cde.entities.get_entity_files_download_url(
            entity_oid=self.entity[0].oid,
            project_oid=self.environment.project_oid,
            params={"version_oid": versions[0].oid, "view": True},
        )
        StorageS3(file[0].url, session=self.client).download()

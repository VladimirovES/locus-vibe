import os
import time

import faker
from locust import task

from config import fake
from tasks.SC.base_user import BaseUserSC
from http_clients.cde.models import (
    CreateFolderRequest,
    GenerateFileUploadLinkRequestSchema,
    CreateEntityRequestSchema,
    MimeType,
    CreateApprovalProcessTemplateRequest,
    ApprovalTemplateStepRequest,
    CreateApprovalProcessRequest,
    EntityToApproveRequest,
    ActionRequest,
    ApproveAction,
)
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData
from my_codegen.http_clients.api_client import StorageS3


class AgreementDocument(BaseUserSC):

    def on_start(self):
        super().on_start()
        self.approve_count = 0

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

        # Создаем шаги согласования
        step_1 = (
            GenerateData(ApprovalTemplateStepRequest)
            .fill_required()
            .set_field(
                minimal_approves_number=1,
                approving_users=[self.environment.user_oid],
            )
            .build()
        )

        step_2 = (
            GenerateData(ApprovalTemplateStepRequest)
            .fill_required()
            .set_field(
                minimal_approves_number=None,
                approving_users=[self.environment.user_oid],
            )
            .build()
        )

        self.steps = [step_1 for _ in range(0, 2)] + [step_2 for _ in range(0, 2)]

        # Создаем шаблон согласования
        template_payload = (
            GenerateData(CreateApprovalProcessTemplateRequest)
            .fill_all_fields()
            .set_field(
                name=fake.cryptocurrency_name() + fake.word() + fake.file_name(),
                steps=self.steps,
                move_to_folder_oid=self.folder[0].oid,
            )
            .build()
        )

        self.template = (
            self.cde.approvalprocesstemplates.create_approval_process_template(
                project_oid=self.environment.project_oid, payload=template_payload
            )
        )

        payload = (
            GenerateData(CreateApprovalProcessRequest)
            .fill_required()
            .set_field(
                name=f"{fake.word()} on file with template {time.time()}",
                steps=self.steps,
                entities=[
                    EntityToApproveRequest(
                        oid=self.entity[0].oid,
                        version_oid=self.entity[0].current_version.oid,
                    )
                ],
            )
            .build()
        )
        self.approval_procces = self.cde.approvalprocesses.create_approval_process(
            project_oid=self.environment.project_oid, payload=payload
        )

        self.approve_count = 0

    def create_new_entity_and_approval_process(self):
        """Создаем новую сущность и новое согласование"""
        # Загружаем новый файл
        current_dir = os.path.dirname(os.path.abspath(__file__))
        static_file = os.path.join(current_dir, "../../../static", "file.pdf")

        file_names = [f"{fake.file_name()}_{time.time()}.pdf"]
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

        # Создаем новую сущность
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

        new_entity = self.cde.entities.create_entities(
            payload=payload, project_oid=self.environment.project_oid
        )

        time.sleep(4)
        payload = (
            GenerateData(CreateApprovalProcessRequest)
            .fill_required()
            .set_field(
                name=f"{fake.word()} on file with template {time.time()}",
                steps=self.steps,
                entities=[
                    EntityToApproveRequest(
                        oid=new_entity[0].oid,
                        version_oid=new_entity[0].current_version.oid,
                    )
                ],
            )
            .build()
        )
        self.approval_procces = self.cde.approvalprocesses.create_approval_process(
            project_oid=self.environment.project_oid, payload=payload
        )

        self.approve_count = 0

    @task
    def get_approval(self):
        get_proces = self.cde.approvalprocesses.get_approval_process_detail(
            project_oid=self.environment.project_oid,
            approval_process_oid=self.approval_procces.oid,
        )

        time.sleep(3)

        self.cde.approvalprocesses.approve_step(
            approval_process_oid=get_proces.oid,
            step_oid=get_proces.current_step.oid,
            project_oid=self.environment.project_oid,
            payload=ActionRequest(
                action=ApproveAction.approve, comment=fake.sentence()
            ),
        )

        # Увеличиваем счетчик approve
        self.approve_count += 1

        if self.approve_count >= len(self.steps):
            # Создаем новую сущность и новое согласование
            self.create_new_entity_and_approval_process()

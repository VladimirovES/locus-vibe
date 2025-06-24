from http_clients.checkpoints.models import CheckpointCreate, AccessPassCreate, AccessPassShortRead
from tasks.SC.SL.data.payloads import DocumentData
from tasks.SC.SL.documents import BaseDocumentUser

from locust import task

from tasks.SC.checkpoint.data.payloads import DocumentCheckpoint
from tasks.SC.data import TestData
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData


class VisitSession(BaseDocumentUser):

    def on_start(self):
        super().on_start()
        # create document
        self.template = self._create_template(template_payload=DocumentCheckpoint.template)
        print('ШАБЛОН', self.template)
        self._create_document(delay_before=2, delay_after=2)

        # sign document
        actions = len(self.document_response.actions)
        for i in range(actions):
            get_document = self._get_document()
            payload = DocumentData.build_approve_document_request(get_document)
            self.sl.documents.approve_document(
                document_id=self.document_response.id,
                payload=payload
            )

        payload = GenerateData(CheckpointCreate).fill_all_fields().build()
        self.checkpoint = self.checkpoints.checkpoints.route_post_data_callback(
            project_oid=TestData.project_oid,
            payload=payload)

        payload = (GenerateData(AccessPassCreate)
                   .fill_required()
                   .set_field(checkpoint_oid=self.checkpoint.oid,
                              files=[],
                              comment='Test_LOAD',
                              pass_type=True)
                   .build())

        self.access_pass: AccessPassShortRead = self.checkpoints.accesspasses.create_access_pass(
            project_oid=TestData.project_oid,
            payload=payload
        )

    @task
    def create_visit_session(self):
        self.checkpoints.visitsessions.create_session(project_oid=TestData.project_oid,
                                                      access_pass_oid=self.access_pass.oid)

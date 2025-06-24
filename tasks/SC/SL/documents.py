from config import handle_assertions
from http_clients.monolith.models import DocumentResponse, GetDocumentResponse, ApproveDocumentRequest
from tasks.SC.SL.assertions.documents import DocumentAssertions, DocumentTemplateAssert, TemplateAssertions
from tasks.SC.SL.data.payloads import DocumentData
from tasks.SC.base_user import BaseUserSC
from locust import task
from tasks.SC.data import TestData, fake
import time


class BaseDocumentUser(BaseUserSC):
    abstract = True
    template_payload = None

    """Базовый класс с общей функциональностью для работы с документами"""

    def on_start(self):
        super().on_start()
        self.template = self._create_template()
        self.document_response = None
        self.document_request = None

    def _create_template(self, template_payload=None):
        """Создает шаблон для документов"""
        template = template_payload if template_payload else DocumentData.template_request
        return self.sl.templates.create_template(
            payload=template
        )

    def _generate_document_title(self):
        """Генерирует уникальное название документа"""
        return f"TEST_LOAD_{fake.cryptocurrency_name()}_{fake.uuid4()}"

    def _build_document_payload(self):
        """Создает payload для документа с уникальным названием"""
        payload = DocumentData.build_document_payload(template_response=self.template)
        payload.title = self._generate_document_title()
        return payload

    def _create_document(self, delay_before=0, delay_after=0):
        """
        Создает документ с опциональными задержками

        """
        self.document_request = self._build_document_payload()

        time.sleep(delay_before)

        self.document_response = self.sl.documents.create_document(
            payload=self.document_request
        )

        time.sleep(delay_after)

        return self.document_response

    def _get_document(self):
        """Получает документ по ID"""
        return self.sl.documents.get_document(
            document_id=self.document_response.id
        )

    def _perform_document_assertions(self, get_document):
        """Выполняет стандартные проверки документа"""
        DocumentAssertions(get_document, self.document_request).payload_in_response()
        DocumentAssertions(get_document).actual_stage(index_signer=0)
        DocumentTemplateAssert(get_document, self.template).form_data_response_template_eql_doc()


class CreateDocument(BaseDocumentUser):
    """Тест создания документов"""

    @task
    # @handle_assertions
    def create_document(self):
        self._create_document()
        get_document = self._get_document()
        self._perform_document_assertions(get_document)


class GetDocument(BaseDocumentUser):
    """Тест получения документов"""

    def on_start(self):
        super().on_start()
        self._create_document(delay_before=2, delay_after=1.6)

    @task
    # @handle_assertions
    def get_document(self):
        get_document = self._get_document()
        self._perform_document_assertions(get_document)


class IncomingDocuments(BaseDocumentUser):
    """Тест получения входящих документов"""

    @task
    def get_incoming_documents(self):
        self.sl.documents.incoming_documents(
            project_id=TestData.project_id,
            page=1,
            per_page=25,
            order_by="id"
        )


class SignDocuments(BaseDocumentUser):
    """Тест подписания документов"""

    def on_start(self):
        super().on_start()
        self._create_document(delay_before=2, delay_after=2)

    @task
    def sign_document(self):
        actions = len(self.document_response.actions)
        for i in range(actions):
            get_document = self._get_document()
            payload = DocumentData.build_approve_document_request(get_document)
            self.sl.documents.approve_document(
                document_id=self.document_response.id,
                payload=payload
            )

        self._create_document(delay_before=2, delay_after=2)


class SearchDocument(BaseDocumentUser):
    """Тест поиска документов"""

    def on_start(self):
        super().on_start()
        self._create_document(delay_before=2, delay_after=1)

    @task
    def search_document(self):
        self.sl.documents.incoming_documents(
            project_id=TestData.project_id,
            title=self.document_response.title
        )


class EditDocument(BaseDocumentUser):
    """Тест редактирования документов"""

    def on_start(self):
        super().on_start()
        self._create_document(delay_before=1.8, delay_after=1.8)
        self.get_document = self._get_document()

    @task
    def update_document(self):
        data = fake.sentence()
        template_type = self.get_document.points[0].template_type

        for form_data in self.get_document.form_data:
            if form_data.template_point_id == template_type:
                template_type = form_data.id
                print("type of template_type", form_data.type)
                break

        self.sl.documents.update_point(
            document_id=self.document_response.id,
            data=data,
            template_type=template_type
        )

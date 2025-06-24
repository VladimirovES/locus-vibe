from config import handle_assertions
from tasks.SC.SL.assertions.documents import TemplateAssertions
from tasks.SC.SL.data.payloads import DocumentData
from tasks.SC.base_user import BaseUserSC

from locust import task

from tasks.SC.data import TestData


class GetTemplate(BaseUserSC):
    def on_start(self):
        super().on_start()
        self.template = self.sl.templates.create_template(
            payload=DocumentData.template_request
        )

    @task
    # @handle_assertions
    def get_template(self):
        get_template = self.sl.templates.get_template(project_id=TestData.project_id,
                                                      template_id=self.template.id)

        (TemplateAssertions(DocumentData.template_request, get_template)
         .compare_form_data_detailed())


class GetTemplatesList(BaseUserSC):
    @task
    def get_templates_list(self):
        self.sl.templates.get_template_list(project_id=TestData.project_id)

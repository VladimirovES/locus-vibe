import time

from http_clients.monolith.models import DocumentReportRequest
from tasks.SC.base_user import BaseUserSC

from locust import task

from tasks.SC.data import TestData


class GetObjectReporting(BaseUserSC):
    @task
    def get_reports(self):
        self.sl.reportings.list_reporting_objects()
        time.sleep(1.8)
        payload_dict = {
            "fields": [{"name": "title", "text": "Название", "type": "text", "is_visible": True, "id": "title"},
                       {"name": "template", "text": "Шаблон", "type": "text", "is_visible": True, "id": "template"},
                       {"name": "author", "text": "Автор", "type": "user", "is_visible": True, "id": "author"},
                       {"name": "company", "text": "Компания", "type": "text", "is_visible": True, "id": "company"},
                       {"name": "status", "text": "Статус", "type": "text", "is_visible": True, "id": "status"},
                       {"name": "attachments", "text": "Вложения", "type": "file", "is_visible": True,
                        "id": "attachments"},
                       {"name": "id", "text": "id", "type": "id", "is_visible": True, "id": "id"}]}

        self.sl.reportings.filter_fields_documents(project_id=TestData.project_id)
        self.sl.reportings.view_data_list(project_id=TestData.project_id,
                                          payload=DocumentReportRequest(**payload_dict)
                                          )


class DownloadExcel(BaseUserSC):

    @task
    def download_excel(self):
        payload_dict = {
            "fields": [{"name": "title", "text": "Название", "type": "text", "is_visible": True, "id": "title"},
                       {"name": "template", "text": "Шаблон", "type": "text", "is_visible": True, "id": "template"},
                       {"name": "author", "text": "Автор", "type": "user", "is_visible": True, "id": "author"},
                       {"name": "company", "text": "Компания", "type": "text", "is_visible": True, "id": "company"},
                       {"name": "status", "text": "Статус", "type": "text", "is_visible": True, "id": "status"},
                       {"name": "attachments", "text": "Вложения", "type": "file", "is_visible": True,
                        "id": "attachments"},
                       {"name": "id", "text": "id", "type": "id", "is_visible": True, "id": "id"}]}

        # self.sl.reportings.check_download()
        self.sl.reportings.download_xlsx(
            project_id=TestData.project_id,
            payload=DocumentReportRequest(**payload_dict)
        )
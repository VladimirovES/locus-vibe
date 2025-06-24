from locust import LoadTestShape

from tasks.SC.SL.documents import CreateDocument, IncomingDocuments, SignDocuments, SearchDocument, EditDocument
from tasks.SC.SL.templates import GetTemplate, GetTemplatesList
from tasks.SC.SL.reportings import GetObjectReporting, DownloadExcel
from tasks.SC.SL.users import GetUsers

# Templates
GetTemplate.weight = 20
GetTemplatesList.weight = 18

# Documents
CreateDocument.weight = 25
IncomingDocuments.weight = 15
SignDocuments.weight = 30
SearchDocument.weight = 15
EditDocument.weight = 15

# Reports
GetObjectReporting.weight = 15
DownloadExcel.weight = 15
GetUsers.weight = 10


class ContinuousRampUpShape(LoadTestShape):
    users_per_second = 0.25  # 15 пользователей в минуту
    max_users = 2000
    spawn_rate = 10

    def tick(self):
        run_time = self.get_run_time()

        target_users = int(self.users_per_second * run_time)

        if target_users > self.max_users:
            target_users = self.max_users

        return (target_users, self.spawn_rate)

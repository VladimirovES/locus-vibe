from tasks.SC.cde.get_folders import GetFolders
from tasks.SC.cde.issues import Issues
from tasks.SC.cde.upload_document import UploadDocument
from tasks.SC.cde.upload_model import UploadModel
from tasks.SC.cde.view_model import ViewModel
from tasks.SC.cde.view_document import ViewDocument
from tasks.SC.cde.add_version_entity import AddedVersionEntity
from tasks.SC.cde.agreement import AgreementDocument
from tasks.SC.cde.role_model import RoleModel

from locust import LoadTestShape

ViewModel.weight = 40
ViewDocument.weight = 40
GetFolders.weight = 24
UploadDocument.weight = 30
UploadModel.weight = 30
AddedVersionEntity.weight = 24
AgreementDocument.weight = 18
RoleModel.weight = 14
Issues.weight = 17

__all__ = [
    "GetFolders",
    "UploadDocument",
    "UploadModel",
    "ViewModel",
    "ViewDocument",
    "AddedVersionEntity",
    "AgreementDocument",
    "RoleModel",
    "Issues"
]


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

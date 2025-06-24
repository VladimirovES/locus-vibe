import os
from typing import Union, List

from http_clients.cde.endpoints.entities_client import Entities
from http_clients.cde.endpoints.folders_client import Folders
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData
from my_codegen.http_clients.api_client import StorageS3
from http_clients.cde.models import (
    GenerateFileUploadLinkRequestSchema,
    CreateFolderRequest,
    MimeType,
    CreateEntityRequestSchema,
)
import faker


fake = faker.Faker()


def prepare_test_data(environment, token):
    environment.project_oid = TestData.project_oid
    environment.user_oid = TestData.user_oid
    environment.base_url = os.getenv("BASE_URL")
    print("=" * 80)
    print(f"ПОДГОТОВКА ДАННЫХ ДЛЯ ТЕСТИРОВАНИЯ")
    print(f"Проект OID: {environment.project_oid}")
    print(f"Base URL: {environment.base_url}")
    print("=" * 80)

    # Создаем корневую папку
    payload = [GenerateData(CreateFolderRequest).fill_required().build()]
    folders_obj = Folders(auth_token=token, base_url=environment.base_url)
    root_folder = folders_obj.create_folders(
        payload=payload, project_oid=environment.project_oid
    )
    print(
        f"[+] Создана корневая папка с OID: {root_folder[0].oid}, Name: {root_folder[0].name}"
    )

    # Создаем вложенные папки
    folder_count = int(os.getenv("FOLDER_COUNT", "0"))
    print(f"Будет создано вложенных папок: {folder_count}")

    last_folder = root_folder
    for i in range(folder_count):
        payload = [
            GenerateData(CreateFolderRequest)
            .fill_required()
            .set_field(
                parent_folder_oid=root_folder[0].oid, name=f"TEST_load_folder_{i}"
            )
            .build()
        ]
        sub_folder = folders_obj.create_folders(
            payload=payload, project_oid=environment.project_oid
        )
        last_folder = sub_folder
        print(
            f"[+] Создана вложенная папка {i + 1}/{folder_count} с OID: {sub_folder[0].oid}, Name: {sub_folder[0].name}"
        )

    # Путь к статическому файлу
    current_dir = os.path.dirname(os.path.abspath(__file__))
    static_file = os.path.join(current_dir, "../../static", "file.pdf")

    # Создаем сущности
    entity_count = int(os.getenv("ENTITY_COUNT", "0"))
    print(f"Будет создано сущностей: {entity_count}")

    if entity_count > 0:
        file_names = [f"TEST_{fake.file_name()}_{i}.pdf" for i in range(entity_count)]
        entities_obj = Entities(auth_token=token, base_url=environment.base_url)
        entity_payload_list = []

        for index, name in enumerate(file_names):
            print(f"Обработка файла {index + 1}/{entity_count}: {name}")
            files_payload = [GenerateFileUploadLinkRequestSchema(filename=name)]
            file_responses = entities_obj.generate_upload_urls(
                payload=files_payload, project_oid=environment.project_oid
            )
            file_response = file_responses[0]

            try:
                StorageS3(file_response.url, session=None).upload(file_path=static_file)
                converted_file = file_response.model_copy(
                    update={"mime_type": MimeType(root=file_response.mime_type)}
                )
                entity_obj = (
                    GenerateData(CreateEntityRequestSchema)
                    .set_field(
                        name=f"TEST_{name}{fake.uuid4()})",
                        files=[converted_file],
                        type="pdf",
                        folder_oid=last_folder[0].oid,
                    )
                    .fill_required()
                    .build()
                )
                entity_payload_list.append(entity_obj)
            except Exception as e:
                print(f"[-] Ошибка при загрузке файла {name}: {e}")

        if entity_payload_list:
            try:
                entities = entities_obj.create_entities(
                    payload=entity_payload_list, project_oid=environment.project_oid
                )
                print(f"[+] Успешно создано {len(entities)} сущностей")
            except Exception as e:
                print(f"[-] Ошибка при создании сущностей: {e}")

    print("\n" + "=" * 80)
    print("ПОДГОТОВКА ДАННЫХ ЗАВЕРШЕНА")
    print("=" * 80 + "\n")


class TestData:
    # Production data
    project_oid = "7ee65151-3499-43a2-b4fe-ff14f0761e60"
    project_id = 15
    user_oid = "96b39cb1-e8a2-4dbd-9514-373ea216c000"
    user_id = 1048653
    user_document_id = 84
    # TODO посмотреть что за юзер
    second_user_oid = "597d7ead-103e-4885-a5d7-1cfdfe3bd753"
    second_user_id = None

    permissions = [
        "a3545e00-0fc9-4c91-b580-280916e9cd88",
        "3b92ce00-6570-42a7-999d-172a083d3561",
        "a239a709-78cc-4c3d-800a-36e389b30c00",
        "087ef68d-f5fc-4a4f-8355-f59fa4ec8279",
        "d0b04d1e-e793-465a-ad95-add6360da084",
        "b65c5105-77ac-4e4f-836d-d540252f49ff",
        "7de7df96-c820-4a22-bdb6-75dfce820ead",
        "ad21e773-cd4c-4856-aa63-90f459027d17",
        "b2f1b483-8c5a-4622-aa17-bc5b906f6525",
        "c79bf4ca-50ad-4955-8e42-d50119ed2095",
        "30a01de6-dd02-494f-ba54-e6feb587edd9",
        "4627c6da-5cdd-43f4-829d-2b6045092e74",
        "36c74151-c125-4d2e-ab16-42630f867561",
        "dbd58bf5-d05f-4ae4-8d61-34e2509e5394",
        "797b4773-b5e5-4a5b-8199-8ed8f8d5bd70"
    ]

    # TestData
    # project_oid = "90b29ed7-d90a-4f75-b29d-b70b3a02040a"
    # project_id = 5602
    #
    # user_oid = "44af96b8-ef9c-4e52-aecc-a1e9dee556d9"
    # user_id = 1572022
    # user_document_id = 10000
    #
    # second_user_oid = "6b1f8d85-42b5-4b2b-bfd4-a555752fea25"
    #
    # permissions = [
    #     "9ddb11c8-4b3a-471b-b80e-a17b19fe4c75",
    #     "48831d9f-97b9-4d94-b8d8-376b896d0031",
    #     "5ad5d317-c41e-47ef-aff7-be2cca46e48d",
    #     "b26fab2f-4232-41f3-a694-c4df594a9364",
    #     "5984845d-b5ce-4e47-bc02-c35f55958a8e",
    #     "32e5402c-2e3e-4deb-9116-a7fdc265ac66",
    #     "c5f7795b-8446-48ce-a2f6-9fe5b3c9c6ff",
    #     "9af3a6fd-8aca-4c36-acdf-cb29de166cb8",
    #     "52e2defe-cd6f-48c8-98e1-cf3391a902a5",
    #     "d66bccc7-9421-49ba-bb5d-f1ab4fade174",
    #     "c7fe8058-3e9e-42f7-bc44-39fb7409cdfe",
    #     "79419b3e-61b7-4887-b052-eca931d70cd9"
    # ]
    #
    #

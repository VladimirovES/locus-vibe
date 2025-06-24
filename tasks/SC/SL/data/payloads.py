from typing import List, Union

from config import logger
from http_clients.monolith.models import (TemplateRequest, TemplateResponse, DocumentPayload, FormDataResponse, \
                                          DocumentAttachmentPayload, AdmittedUsersPayload, DocumentFormData,
                                          GetDocumentResponse, ApproveDocumentRequest)

from datetime import datetime, timedelta


class PrepareDocumentData:
    template_request_dict = {
        "template_name": "ЗИ (Тип 1)",
        "project": 15,
        "html_body": "<div class=\"template-constructor\" data-orientation=\"portrait\"><div style=\"text-align:center\"> <span data-type=\"text\" id=\"1678789550776\"> Текст </span></div><div style=\"text-align:center\">ЗИ (Тип 1)</div><div><span data-type=\"table\" id=\"1669982305884\"> <strong>Таблица </strong></span></div><div><strong><span style=\"font-size:16pt;line-height:23.68pt\">Раздел </span></strong><span data-type=\"text_options\" id=\"1666871957626\"> Текст </span></div><div></div><div><strong>Этаж <span data-type=\"text\" id=\"1688628213467\"> Текст </span></strong></div><div></div><div><strong>Номер(а) листов основного комплекта РД </strong><span data-type=\"text\" id=\"1688628271712\"> Текст </span></div><div></div><div><span style=\"font-size:13pt;line-height:19.24pt\"><strong>Шифр и код проекта</strong> - <span data-type=\"text\" id=\"1665145601543\"> Текст </span></span><strong><span style=\"font-size:14pt;line-height:20.72pt\">ЛОТ № </span></strong><span data-type=\"text_options\" id=\"1748844432382\"> Текст </span></div><div><strong><span style=\"font-size:13pt;line-height:19.24pt\">Дата отправки<span data-type=\"date\" id=\"1666870743621\"> Дата </span></span></strong></div><div><span style=\"font-size:13pt;line-height:19.24pt\"><strong>Ожидаемый срок</strong><span data-type=\"date\" id=\"1666879092268\"> Дата </span></span></div><div></div><div><span style=\"font-size:13pt;line-height:19.24pt\"><strong>Название Технического решения </strong><span data-type=\"text\" id=\"1669896470611\"> Текст </span><strong>Количество листов</strong></span><span data-type=\"text\" id=\"1669981164130\"> Текст </span></div><div><span style=\"font-size:10pt;line-height:14.8pt\"><i><u><strong>Внимание:</strong> В рамках решения вопросов ЗИ(тип 1), Подрядчик предлагает решение в виде эскиза с описанием</u></i></span></div><div><span style=\"font-size:13pt;line-height:19.24pt\"><strong>Содержание запроса: </strong><span data-type=\"text\" id=\"1665145928703\"> Текст </span></span></div><div><span style=\"font-size:10pt;line-height:14.8pt\"><i><u><strong>Внимание:</strong> Подрядчик не предоставляет расчеты, например, полный перерасчёт инженерной системы</u></i></span></div><div></div><div><strong>Оценка влияния на сроки:</strong><span style=\"font-size:13pt;line-height:19.24pt\"><span data-type=\"text\" id=\"1665145987360\"> Текст </span></span></div><div></div><div><strong>Ответ на запрос (согласование):</strong><span data-type=\"text_options\" id=\"1683106973294\"> Текст </span></div><div><span data-type=\"text\" id=\"1683106989783\"> Текст </span></div><div><i><u><span style=\"font-size:10pt;line-height:14.8pt\"><strong>Внимание:</strong></span></u></i> <i><u><span style=\"font-size:10pt;line-height:14.8pt\"><strong>«Напоминаем, что подписание Генеральным Проектировщиком настоящего ЗИ, подтверждает соблюдение пункта 3.6 Регламента Взаимодействия Сторон.»</strong></span></u></i></div><div></div><div><strong><span style=\"font-size:13pt;line-height:19.24pt\">Список прилагаемых файлов от отправителя запроса:</span></strong></div><div><span data-type=\"text\" id=\"1665146088026\"> Текст </span></div><div><strong><span style=\"font-size:13pt;line-height:19.24pt\">Список прилагаемых файлом для ответа на запрос:</span></strong></div><div><span data-type=\"text\" id=\"1665146221367\"> Текст </span></div><div></div><div>Генеральный проектировщик: <span data-type=\"signer\" id=\"1665146415267\"> Подписант </span></div><div>Генеральный подрядчик: <span data-type=\"signer\" id=\"1666181058259\"> Подписант </span></div><div>Агент: <span data-type=\"signer\" id=\"1669981293507\"> Подписант </span></div><div></div><div>Субподрядчик: <span data-type=\"user\" id=\"1696921019165\"> Сотрудник </span></div><div></div><div>Ответственные Специалисты Проектного офиса:</div><div><span data-type=\"table\" id=\"1666879709013\"> Таблица </span></div><div></div><div>Внесение доработок: </div><div>Автор <span data-type=\"text\" id=\"1696921356432\"> Текст </span></div><div><span data-type=\"signer\" id=\"1696921361509\"> Подписант </span></div><div>Проверяющий проектного офиса<span data-type=\"signer\" id=\"1696921363439\"> Подписант </span></div><div></div><div>Ответственные специалисты ГППГ:</div><div><span data-type=\"table\" id=\"1666879979508\"> Таблица </span></div><div></div><div>Внесение доработок: </div><div>Автор<span data-type=\"text\" id=\"1696921623852\"> Текст </span></div><div><span data-type=\"signer\" id=\"1696921627092\"> Подписант </span></div><div>Проверяющий ГППГ<span data-type=\"signer\" id=\"1696921629440\"> Подписант </span></div><div></div><div> Скан прикреплен<span data-type=\"table\" id=\"1681475648612\"> Таблица </span></div><div> № акта о передачи <span data-type=\"text\" id=\"1669994328369\"> Текст </span></div><div> <span data-type=\"signer\" id=\"1669981488043\"> Подписант </span> </div></div>",
        "attachments": [
            {
                "title": "Поле для вложений подрядчика (PDF обязательно без архива, остальное можно в нем)",
                "required": True
            },
            {
                "title": "Поле для проектировщика",
                "required": False
            },
            {
                "title": "Поле для скана ТР",
                "required": False
            },
            {
                "title": "Письмо об отзыве ТР (ВЛОЖИТЬ ДОКУМЕНТ WORD)",
                "required": False
            }
        ],
        "form_data": [
            {
                "css_selector": "1678789550776",
                "title": "Название документа (СКОПИРУЙТЕ БЕЗ ИЗМЕНЕНИЙ НАЗВАНИЕ ДОКУМЕНТА ИЗ ШАПКИ, НИЧЕГО МЕНЯТЬ В ШАПКЕ КАТЕГОРИЧЕСКИ НЕЛЬЗЯ!)",
                "type": "text",
                "required": True,
                "args": None
            },
            {
                "css_selector": "1669982305884",
                "title": "Этап",
                "type": "table",
                "args": {
                    "columns": [
                        {
                            "args": {
                                "options": [
                                    "1",
                                    "2",
                                    "2.1",
                                    "2.2",
                                    "2.3",
                                    "3",
                                    "3.1.1",
                                    "3.1.2",
                                    "3.2",
                                    "3.3",
                                    "4",
                                    "5",
                                    "6",
                                    "7",
                                    "8",
                                    "9",
                                    "10",
                                    "12",
                                    "13",
                                    "14",
                                    "15",
                                    "16",
                                    "17",
                                    "19",
                                    "20",
                                    "21",
                                    "22",
                                    "23",
                                    "24",
                                    "25",
                                    "25.1",
                                    "25.2"
                                ]
                            },
                            "col_type": "text_options",
                            "required": True,
                            "col_title": "Этап"
                        }
                    ],
                    "numbering": False
                }
            },
            {
                "css_selector": "1666871957626",
                "title": "Раздел",
                "type": "text_options",
                "required": True,
                "args": {
                    "options": [
                        "ОБЩ",
                        "АР",
                        "КР",
                        "АИ",
                        "ЭОМ",
                        "ВК",
                        "ОВ1",
                        "ОВ2",
                        "ХС",
                        "АВТ",
                        "СС",
                        "АПС",
                        "ВПТ",
                        "ГПТ",
                        "ТХ",
                        "ММ",
                        "КМС",
                        "СГП",
                        "АСЗ",
                        "АУВПТ",
                        "ВПВ",
                        "АУГПТ",
                        "АК",
                        "АО ",
                        "ПГ",
                        "Д",
                        "СКС.КС",
                        "СКС.СС",
                        "ЭЛО",
                        "СОУЭ",
                        "АППЗ",
                        "АИС",
                        "КС",
                        "СПД/ЦТВ",
                        "ТЛФ",
                        "КВ",
                        "ИНО"
                    ]
                }
            },
            {
                "css_selector": "1688628213467",
                "title": "Этаж",
                "type": "text",
                "required": True,
                "args": None
            },
            {
                "css_selector": "1688628271712",
                "title": "Введите номер(а) листов РД, на котором приведены технические решения, представленные на схеме, в формате 1, 2, 3…",
                "type": "text",
                "required": True,
                "args": None
            },
            {
                "css_selector": "1665145601543",
                "title": "Введите шифр и код проекта",
                "type": "text",
                "required": True,
                "args": None
            },
            {
                "css_selector": "1748844432382",
                "title": "ЛОТ №, Укажите 0 – для всех этапов кроме 25.2",
                "type": "text_options",
                "required": True,
                "args": {
                    "options": [
                        "0",
                        "1",
                        "2",
                        "3",
                        "4",
                        "5",
                        "6",
                        "7",
                        "8",
                        "9",
                        "10",
                        "11",
                        "12",
                        "13"
                    ]
                }
            },
            {
                "css_selector": "1666870743621",
                "title": "Дата отправки",
                "type": "date",
                "required": True,
                "args": {
                    "auto_now_add": True
                }
            },
            {
                "css_selector": "1666879092268",
                "title": "Срок ответа (НЕ БОЛЕЕ 5 ДНЕЙ)",
                "type": "date",
                "required": True,
                "args": {
                    "auto_now_add": False
                }
            },
            {
                "css_selector": "1669896470611",
                "title": "Название ЗИ (Тип 1)",
                "type": "text",
                "required": True,
                "args": None
            },
            {
                "css_selector": "1669981164130",
                "title": "Количество листов в ЗИ (Тип 1)",
                "type": "text",
                "required": True,
                "args": None
            },
            {
                "css_selector": "1665145928703",
                "title": "В рамках решения вопросов ЗИ(тип 1), Подрядчик предлагает решение в виде эскиза с описанием",
                "type": "text",
                "required": True,
                "args": None
            },
            {
                "css_selector": "1665145987360",
                "title": "Оценка влияния на сроки",
                "type": "text",
                "required": True,
                "args": None
            },
            {
                "css_selector": "1683106973294",
                "title": "Выберите вариант ответа (ЗАПОЛНЯЕТСЯ ПРОЕКТИРОВЩИКОМ, ОБЯЗАТЕЛЬНО К ЗАПОЛНЕНИЮ)",
                "type": "text_options",
                "required": False,
                "args": {
                    "options": [
                        "Согласование(в т.ч. с комментариями)",
                        "Мотивированный отказ(нормативно или технически обоснованный)",
                        "Альтернативное решение"
                    ]
                }
            },
            {
                "css_selector": "1683106989783",
                "title": "Ответ на запрос (ЗАПОЛНЯЕТСЯ ПРОЕКТИРОВЩИКОМ, ОБЯЗАТЕЛЬНО К ЗАПОЛНЕНИЮ)",
                "type": "text",
                "required": False,
                "args": None
            },
            {
                "css_selector": "1665146088026",
                "title": "Список приложенных к запросу файлов (ПОЛЕ ДЛЯ ПОДРЯДЧИКА)",
                "type": "text",
                "required": True,
                "args": None
            },
            {
                "css_selector": "1665146221367",
                "title": "Список приложенных к ответу на запрос файлов (ПОЛЕ ДЛЯ ПРОЕКТИРОВЩИКА)",
                "type": "text",
                "required": False,
                "args": None
            },
            {
                "css_selector": "1665146415267",
                "title": "Подпись Ген.проектировщика ГППГ",
                "type": "signer",
                "required": True,
                "args": {
                    "is_blocked": True,
                    "auto_now_add": False,
                    "allowed_to_sign_users": [
                        1048653
                    ]
                }
            },
            {
                "css_selector": "1666181058259",
                "title": "Подпись Ген. подрядчика ООО «ЦИСК»",
                "type": "signer",
                "required": True,
                "args": {
                    "is_blocked": True,
                    "auto_now_add": False,
                    "allowed_to_sign_users": [
                        1048653
                    ]
                }
            },
            {
                "css_selector": "1669981293507",
                "title": "Подпись агента",
                "type": "signer",
                "required": True,
                "args": {
                    "is_blocked": True,
                    "auto_now_add": False,
                    "allowed_to_sign_users": [
                        1048653
                    ]
                }
            },
            {
                "css_selector": "1696921019165",
                "title": "Субподрядчик (автор запроса)",
                "type": "user",
                "required": True,
                "args": {
                    "auto_now_add": True
                }
            },
            {
                "css_selector": "1666879709013",
                "title": "Специалисты Проектного офиса",
                "type": "table",
                "args": {
                    "columns": [
                        {
                            "col_type": "signer",
                            "required": True,
                            "col_title": "Специалисты Проектного офиса",
                            "is_blocked": True,
                            "auto_now_add": False,
                            "allowed_to_sign_users": [
                                1048653
                            ]
                        }
                    ],
                    "numbering": False
                }
            },
            {
                "css_selector": "1696921356432",
                "title": "Комментарий автора к исправлениям",
                "type": "text",
                "required": False,
                "args": None
            },
            {
                "css_selector": "1696921361509",
                "title": "Автор корректировок",
                "type": "signer",
                "required": False,
                "args": {
                    "is_blocked": True,
                    "auto_now_add": False
                }
            },
            {
                "css_selector": "1696921363439",
                "title": "Проверяющий корректировки специалист проектного офиса",
                "type": "signer",
                "required": True,
                "args": {
                    "is_blocked": True,
                    "auto_now_add": False
                }
            },
            {
                "css_selector": "1666879979508",
                "title": "Специалисты по направлению  ГППГ",
                "type": "table",
                "args": {
                    "columns": [
                        {
                            "col_type": "signer",
                            "required": True,
                            "col_title": "Специалисты ГППГ",
                            "is_blocked": True,
                            "auto_now_add": False
                        }
                    ],
                    "numbering": False
                }
            },
            {
                "css_selector": "1696921623852",
                "title": "Комментарий автора к исправлениям",
                "type": "text",
                "required": False,
                "args": None
            },
            {
                "css_selector": "1696921627092",
                "title": "Автор корректировок",
                "type": "signer",
                "required": False,
                "args": {
                    "is_blocked": True,
                    "auto_now_add": False
                }
            },
            {
                "css_selector": "1696921629440",
                "title": "Проверяющий корректировки ГППГ",
                "type": "signer",
                "required": False,
                "args": {
                    "is_blocked": True,
                    "auto_now_add": False
                }
            },
            {
                "css_selector": "1681475648612",
                "title": "Скан прикреплен",
                "type": "table",
                "args": {
                    "columns": [
                        {
                            "col_type": "signer",
                            "required": True,
                            "col_title": "Скан прикреплен",
                            "is_blocked": True,
                            "auto_now_add": False
                        }
                    ],
                    "numbering": False
                }
            },
            {
                "css_selector": "1669994328369",
                "title": "Номер акта о передачи",
                "type": "text",
                "required": False,
                "args": None
            },
            {
                "css_selector": "1669981488043",
                "title": "№ акта передачи закреплен",
                "type": "signer",
                "required": True,
                "args": {
                    "is_blocked": True,
                    "auto_now_add": False,
                    "allowed_to_sign_users": [
                        1048653
                    ]
                }
            }
        ],
        "free_actions_order": False,
        "category": None,
        "admitted_users": {
            "editors": [
                1048653
            ],
            "watchers": []
        },
        "actions_order": [
            {
                "css_selector": "1666879709013",
                "columns_order": [
                    {
                        "position": 0,
                        "status": "Есть комм.ГПЛ"
                    }
                ]
            },
            {
                "css_selector": "1696921361509",
                "status": "Есть ответ Автора"
            },
            {
                "css_selector": "1696921363439",
                "status": "На оценке ГППГ"
            },
            {
                "css_selector": "1666879979508",
                "columns_order": [
                    {
                        "position": 0,
                        "status": "Есть ответ ГППГ"
                    }
                ]
            },
            {
                "css_selector": "1696921627092",
                "status": "Оценка исправлений"
            },
            {
                "css_selector": "1696921629440",
                "status": "Ждет согл. ГППГ"
            },
            {
                "css_selector": "1665146415267",
                "status": "Ждет согл. ГПЛ"
            },
            {
                "css_selector": "1666181058259",
                "status": "Ждет согл. Агента"
            },
            {
                "css_selector": "1669981293507",
                "status": "Ждет скан"
            },
            {
                "css_selector": "1681475648612",
                "columns_order": [
                    {
                        "position": 0,
                        "status": "Скан прикреплен"
                    }
                ]
            },
            {
                "css_selector": "1669981488043",
                "status": "№Акта присвоен"
            }
        ]
    }


class DocumentData:
    @staticmethod
    def build_document_payload(template_response: TemplateResponse, user_id: int = 1048653) -> DocumentPayload:

        def get_default_value_for_field(field: FormDataResponse) -> Union[str, int, List[List[Union[str, int]]]]:

            if field.type == "text":
                return ""

            elif field.type == "text_options":
                if field.args and hasattr(field.args, 'options') and field.args.options:
                    return field.args.options[0]
                return ""

            elif field.type == "date":
                if field.args and hasattr(field.args, 'auto_now_add') and field.args.auto_now_add:
                    return datetime.now().strftime("%Y-%m-%d")
                future_date = datetime.now() + timedelta(days=5)
                return future_date.strftime("%Y-%m-%d")

            elif field.type == "signer":
                return user_id

            elif field.type == "user":
                return user_id

            elif field.type == "table":
                if field.args and hasattr(field.args, 'columns') and field.args.columns:
                    row = []
                    for column in field.args.columns:
                        if column.col_type == "text_options":
                            if column.args and isinstance(column.args, dict) and "options" in column.args:
                                options = column.args["options"]
                                row.append(options[0] if options else "")
                            else:
                                row.append("")
                        elif column.col_type == "signer":
                            row.append(user_id)
                        elif column.col_type == "text":
                            row.append("")
                        elif column.col_type == "date":
                            row.append(datetime.now().strftime("%Y-%m-%d"))
                        else:
                            row.append("")
                    return [row] if row else [["1"]]
                return [["1"]]

            return ""

        form_data = []
        for field in template_response.form_data:
            default_value = get_default_value_for_field(field)
            form_data.append(DocumentFormData(
                template_type=field.id,
                data=default_value
            ))

        attachments = []
        for i, attachment in enumerate(template_response.attachments):
            user_documents = [84] if i == 0 else []

            attachments.append(DocumentAttachmentPayload(
                template_attachment=attachment.id,
                user_documents=user_documents
            ))

        title = f"{template_response.template_name} №1 от {datetime.now().strftime('%d.%m.%Y')}"

        editors = [user.id for user in
                   template_response.admitted_users.editors] if template_response.admitted_users.editors else [user_id]
        watchers = [user.id for user in
                    template_response.admitted_users.watchers] if template_response.admitted_users.watchers else []

        return DocumentPayload(
            template=template_response.id,
            form_data=form_data,
            project=template_response.project,
            attachments=attachments,
            title=title,
            admitted_users=AdmittedUsersPayload(
                editors=editors,
                watchers=watchers
            )
        )

    @staticmethod
    def build_approve_document_request(document: GetDocumentResponse) -> ApproveDocumentRequest:
        """
        Создает ApproveDocumentRequest на основе actual_stage документа

        Логика:
        - Если actual_stage указывает на простое действие (не таблица):
          возвращает ApproveDocumentRequest(action=actual_stage)
        - Если actual_stage указывает на табличное действие с active_table_actions:
          возвращает ApproveDocumentRequest(action=actual_stage, table_action=first_active_table_action.id)
        - Если actual_stage указывает на табличное действие БЕЗ active_table_actions:
          возвращает ApproveDocumentRequest(action=actual_stage)

        Args:
            document: GetDocumentResponse объект с данными документа

        Returns:
            ApproveDocumentRequest: Объект с параметрами для одобрения документа

        Raises:
            ValueError: Если actual_stage не найден или действие не найдено
        """
        actual_stage = document.actual_stage

        if not actual_stage:
            raise ValueError("No actual_stage found in document")

        current_action = None
        for action in document.actions:
            if action.id == actual_stage:
                current_action = action
                break

        if not current_action:
            raise ValueError(f"Action with id {actual_stage} not found")

        logger.info(
            f"Found current action: id={current_action.id}, "
            f"title='{current_action.title}', "
            f"is_table={current_action.is_table}, "
            f"is_complete={current_action.is_complete}"
        )

        if not current_action.is_table:
            logger.info(f"Creating approve request for simple action: {actual_stage}")
            return ApproveDocumentRequest(action=actual_stage)

        logger.info(f"Processing table action: {actual_stage}")

        if not current_action.active_table_actions:
            logger.warning(f"Table action {actual_stage} has no active_table_actions")
            return ApproveDocumentRequest(action=actual_stage)

        first_table_action = current_action.active_table_actions[0]

        logger.info(
            f"Found first active table action: id={first_table_action.id}, "
            f"css_selector='{getattr(first_table_action, 'css_selector', 'N/A')}', "
            f"is_complete={getattr(first_table_action, 'is_complete', 'N/A')}"
        )

        return ApproveDocumentRequest(
            action=actual_stage,
            table_action=first_table_action.id
        )

    @staticmethod
    def check_if_can_approve(document: GetDocumentResponse) -> bool:
        """
        Проверяет, можно ли подписать документ

        Args:
            document: GetDocumentResponse объект с данными документа

        Returns:
            bool: True если можно подписать, False если нет
        """
        try:
            if not document.actual_stage:
                logger.warning("No actual_stage - cannot approve")
                return False

            # Находим текущее действие
            current_action = None
            for action in document.actions:
                if action.id == document.actual_stage:
                    current_action = action
                    break

            if not current_action:
                logger.warning(f"Current action {document.actual_stage} not found")
                return False

            # Проверяем, не завершено ли действие
            if current_action.is_complete:
                logger.info(f"Action {current_action.id} is already complete")
                return False

            # Для табличных действий проверяем table_actions
            if current_action.is_table:
                if not current_action.active_table_actions:
                    logger.warning(f"Table action {current_action.id} has no active table actions")
                    return False

                # Проверяем первый активный table action
                first_table_action = current_action.active_table_actions[0]
                if first_table_action.is_complete:
                    logger.info(f"Table action {first_table_action.id} is already complete")
                    return False

            logger.info(f"Document can be approved at stage {document.actual_stage}")
            return True

        except Exception as e:
            logger.error(f"Error checking if document can be approved: {e}")
            return False

    template_request = TemplateRequest(**PrepareDocumentData.template_request_dict)




response_get= {
    "id": 452,
    "company": {
        "id": 1,
        "title": "ЛИИС Инженерные решения",
        "type": ""
    },
    "actions": [
        {
            "id": 3539,
            "title": "Специалисты Проектного офиса",
            "css_selector": "1666879709013",
            "approving_time": "2025-06-06T12:52:23.910624",
            "is_complete": True,
            "responsible_user": None,
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": True,
            "is_not_negotiate": False,
            "active_table_actions": [],
            "all_table_actions": [
                {
                    "id": 927,
                    "css_selector": "1666879709013-signer-0-0",
                    "is_complete": True,
                    "is_blocked": True,
                    "rejection_reason": None,
                    "is_not_negotiate": False,
                    "comment": None,
                    "responsible_user": {
                        "id": 1048653,
                        "profile": {
                            "first_name": "Евгений",
                            "middle_name": "Сергеевич",
                            "last_name": "Владимиров",
                            "position": "Ведущий специалист по автотестированию",
                            "image": None
                        },
                        "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
                    },
                    "non_blocking_rejection": False,
                    "action_time": "2025-06-06T12:52:23.875727"
                }
            ],
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": None
        },
        {
            "id": 3541,
            "title": "Автор корректировок",
            "css_selector": "1696921361509",
            "approving_time": "2025-06-06T12:57:38.267405",
            "is_complete": True,
            "responsible_user": {
                "id": 1048653,
                "profile": {
                    "first_name": "Евгений",
                    "middle_name": "Сергеевич",
                    "last_name": "Владимиров",
                    "position": "Ведущий специалист по автотестированию",
                    "image": None
                },
                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
            },
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": False,
            "is_not_negotiate": False,
            "active_table_actions": None,
            "all_table_actions": None,
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": "2025-06-06T12:57:38.267419"
        },
        {
            "id": 3542,
            "title": "Проверяющий корректировки специалист проектного офиса",
            "css_selector": "1696921363439",
            "approving_time": "2025-06-06T13:08:27.499122",
            "is_complete": True,
            "responsible_user": {
                "id": 1048653,
                "profile": {
                    "first_name": "Евгений",
                    "middle_name": "Сергеевич",
                    "last_name": "Владимиров",
                    "position": "Ведущий специалист по автотестированию",
                    "image": None
                },
                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
            },
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": False,
            "is_not_negotiate": False,
            "active_table_actions": None,
            "all_table_actions": None,
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": "2025-06-06T13:08:27.499133"
        },
        {
            "id": 3543,
            "title": "Специалисты по направлению  ГППГ",
            "css_selector": "1666879979508",
            "approving_time": None,
            "is_complete": False,
            "responsible_user": None,
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": True,
            "is_not_negotiate": False,
            "active_table_actions": [
                {
                    "id": 929,
                    "title": "Специалисты ГППГ",
                    "css_selector": "1666879979508-signer-0-0",
                    "approving_time": None,
                    "is_complete": False,
                    "responsible_user": {
                        "id": 1048653,
                        "profile": {
                            "first_name": "Евгений",
                            "middle_name": "Сергеевич",
                            "last_name": "Владимиров",
                            "position": "Ведущий специалист по автотестированию",
                            "image": None
                        },
                        "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
                    },
                    "is_blocked": True,
                    "rejection_reason": None,
                    "base_action": 3543,
                    "is_not_negotiate": False,
                    "comment": None,
                    "non_blocking_rejection": False,
                    "action_time": None
                }
            ],
            "all_table_actions": [
                {
                    "id": 929,
                    "css_selector": "1666879979508-signer-0-0",
                    "is_complete": False,
                    "is_blocked": True,
                    "rejection_reason": None,
                    "is_not_negotiate": False,
                    "comment": None,
                    "responsible_user": {
                        "id": 1048653,
                        "profile": {
                            "first_name": "Евгений",
                            "middle_name": "Сергеевич",
                            "last_name": "Владимиров",
                            "position": "Ведущий специалист по автотестированию",
                            "image": None
                        },
                        "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
                    },
                    "non_blocking_rejection": False,
                    "action_time": None
                }
            ],
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": None
        },
        {
            "id": 3546,
            "title": "Автор корректировок",
            "css_selector": "1696921627092",
            "approving_time": None,
            "is_complete": False,
            "responsible_user": {
                "id": 1048653,
                "profile": {
                    "first_name": "Евгений",
                    "middle_name": "Сергеевич",
                    "last_name": "Владимиров",
                    "position": "Ведущий специалист по автотестированию",
                    "image": None
                },
                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
            },
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": False,
            "is_not_negotiate": False,
            "active_table_actions": None,
            "all_table_actions": None,
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": None
        },
        {
            "id": 3547,
            "title": "Проверяющий корректировки ГППГ",
            "css_selector": "1696921629440",
            "approving_time": None,
            "is_complete": False,
            "responsible_user": {
                "id": 1048653,
                "profile": {
                    "first_name": "Евгений",
                    "middle_name": "Сергеевич",
                    "last_name": "Владимиров",
                    "position": "Ведущий специалист по автотестированию",
                    "image": None
                },
                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
            },
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": False,
            "is_not_negotiate": False,
            "active_table_actions": None,
            "all_table_actions": None,
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": None
        },
        {
            "id": 3549,
            "title": "Подпись Ген.проектировщика ГППГ",
            "css_selector": "1665146415267",
            "approving_time": None,
            "is_complete": False,
            "responsible_user": {
                "id": 1048653,
                "profile": {
                    "first_name": "Евгений",
                    "middle_name": "Сергеевич",
                    "last_name": "Владимиров",
                    "position": "Ведущий специалист по автотестированию",
                    "image": None
                },
                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
            },
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": False,
            "is_not_negotiate": False,
            "active_table_actions": None,
            "all_table_actions": None,
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": None
        },
        {
            "id": 3550,
            "title": "Подпись Ген. подрядчика ООО «ЦИСК»",
            "css_selector": "1666181058259",
            "approving_time": None,
            "is_complete": False,
            "responsible_user": {
                "id": 1048653,
                "profile": {
                    "first_name": "Евгений",
                    "middle_name": "Сергеевич",
                    "last_name": "Владимиров",
                    "position": "Ведущий специалист по автотестированию",
                    "image": None
                },
                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
            },
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": False,
            "is_not_negotiate": False,
            "active_table_actions": None,
            "all_table_actions": None,
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": None
        },
        {
            "id": 3551,
            "title": "Подпись агента",
            "css_selector": "1669981293507",
            "approving_time": None,
            "is_complete": False,
            "responsible_user": {
                "id": 1048653,
                "profile": {
                    "first_name": "Евгений",
                    "middle_name": "Сергеевич",
                    "last_name": "Владимиров",
                    "position": "Ведущий специалист по автотестированию",
                    "image": None
                },
                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
            },
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": False,
            "is_not_negotiate": False,
            "active_table_actions": None,
            "all_table_actions": None,
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": None
        },
        {
            "id": 3552,
            "title": "Скан прикреплен",
            "css_selector": "1681475648612",
            "approving_time": None,
            "is_complete": False,
            "responsible_user": None,
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": True,
            "is_not_negotiate": False,
            "active_table_actions": [
                {
                    "id": 931,
                    "title": "Скан прикреплен",
                    "css_selector": "1681475648612-signer-0-0",
                    "approving_time": None,
                    "is_complete": False,
                    "responsible_user": {
                        "id": 1048653,
                        "profile": {
                            "first_name": "Евгений",
                            "middle_name": "Сергеевич",
                            "last_name": "Владимиров",
                            "position": "Ведущий специалист по автотестированию",
                            "image": None
                        },
                        "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
                    },
                    "is_blocked": True,
                    "rejection_reason": None,
                    "base_action": 3552,
                    "is_not_negotiate": False,
                    "comment": None,
                    "non_blocking_rejection": False,
                    "action_time": None
                }
            ],
            "all_table_actions": [
                {
                    "id": 931,
                    "css_selector": "1681475648612-signer-0-0",
                    "is_complete": False,
                    "is_blocked": True,
                    "rejection_reason": None,
                    "is_not_negotiate": False,
                    "comment": None,
                    "responsible_user": {
                        "id": 1048653,
                        "profile": {
                            "first_name": "Евгений",
                            "middle_name": "Сергеевич",
                            "last_name": "Владимиров",
                            "position": "Ведущий специалист по автотестированию",
                            "image": None
                        },
                        "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
                    },
                    "non_blocking_rejection": False,
                    "action_time": None
                }
            ],
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": None
        },
        {
            "id": 3554,
            "title": "№ акта передачи закреплен",
            "css_selector": "1669981488043",
            "approving_time": None,
            "is_complete": False,
            "responsible_user": {
                "id": 1048653,
                "profile": {
                    "first_name": "Евгений",
                    "middle_name": "Сергеевич",
                    "last_name": "Владимиров",
                    "position": "Ведущий специалист по автотестированию",
                    "image": None
                },
                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
            },
            "is_blocked": True,
            "rejection_reason": None,
            "is_table": False,
            "is_not_negotiate": False,
            "active_table_actions": None,
            "all_table_actions": None,
            "comment": None,
            "non_blocking_rejection": False,
            "action_time": None
        }
    ],
    "creator": {
        "id": 1048653,
        "profile": {
            "first_name": "Евгений",
            "middle_name": "Сергеевич",
            "last_name": "Владимиров",
            "position": "Ведущий специалист по автотестированию",
            "image": None
        },
        "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
    },
    "actual_stage": 3543,
    "allow_update_attachments": True,
    "attachments": [
        {
            "id": 1325,
            "title": "Поле для вложений подрядчика (PDF обязательно без архива, остальное можно в нем)",
            "required": True,
            "user_documents": [
                {
                    "id": 84,
                    "title": "1111 (1).xlsx",
                    "owner": 1048653,
                    "file": {
                        "id": 85,
                        "url": "https://simple-solution.liis.su/storage/simple-solution-prod/presentation/files/1111_1.xlsx"
                    }
                }
            ],
            "template_attachment": None
        },
        {
            "id": 1326,
            "title": "Поле для проектировщика",
            "required": False,
            "user_documents": [],
            "template_attachment": None
        },
        {
            "id": 1327,
            "title": "Поле для скана ТР",
            "required": False,
            "user_documents": [],
            "template_attachment": None
        },
        {
            "id": 1328,
            "title": "Письмо об отзыве ТР (ВЛОЖИТЬ ДОКУМЕНТ WORD)",
            "required": False,
            "user_documents": [],
            "template_attachment": None
        }
    ],
    "form_data": [
        {
            "id": 10147,
            "template_point_id": 3930,
            "title": "Название документа (СКОПИРУЙТЕ БЕЗ ИЗМЕНЕНИЙ НАЗВАНИЕ ДОКУМЕНТА ИЗ ШАПКИ, НИЧЕГО МЕНЯТЬ В ШАПКЕ КАТЕГОРИЧЕСКИ НЕЛЬЗЯ!)",
            "type": "text",
            "css_selector": "1678789550776",
            "required": True,
            "args": None
        },
        {
            "id": 10148,
            "template_point_id": 3931,
            "title": "Этап",
            "type": "table",
            "css_selector": "1669982305884",
            "required": None,
            "args": {
                "columns": [
                    {
                        "args": {
                            "options": [
                                "1",
                                "2",
                                "2.1",
                                "2.2",
                                "2.3",
                                "3",
                                "3.1.1",
                                "3.1.2",
                                "3.2",
                                "3.3",
                                "4",
                                "5",
                                "6",
                                "7",
                                "8",
                                "9",
                                "10",
                                "12",
                                "13",
                                "14",
                                "15",
                                "16",
                                "17",
                                "19",
                                "20",
                                "21",
                                "22",
                                "23",
                                "24",
                                "25",
                                "25.1",
                                "25.2"
                            ]
                        },
                        "col_type": "text_options",
                        "required": True,
                        "col_title": "Этап"
                    }
                ],
                "numbering": False
            }
        },
        {
            "id": 10149,
            "template_point_id": 3932,
            "title": "Раздел",
            "type": "text_options",
            "css_selector": "1666871957626",
            "required": True,
            "args": {
                "options": [
                    "ОБЩ",
                    "АР",
                    "КР",
                    "АИ",
                    "ЭОМ",
                    "ВК",
                    "ОВ1",
                    "ОВ2",
                    "ХС",
                    "АВТ",
                    "СС",
                    "АПС",
                    "ВПТ",
                    "ГПТ",
                    "ТХ",
                    "ММ",
                    "КМС",
                    "СГП",
                    "АСЗ",
                    "АУВПТ",
                    "ВПВ",
                    "АУГПТ",
                    "АК",
                    "АО ",
                    "ПГ",
                    "Д",
                    "СКС.КС",
                    "СКС.СС",
                    "ЭЛО",
                    "СОУЭ",
                    "АППЗ",
                    "АИС",
                    "КС",
                    "СПД/ЦТВ",
                    "ТЛФ",
                    "КВ",
                    "ИНО"
                ]
            }
        },
        {
            "id": 10150,
            "template_point_id": 3933,
            "title": "Этаж",
            "type": "text",
            "css_selector": "1688628213467",
            "required": True,
            "args": None
        },
        {
            "id": 10151,
            "template_point_id": 3934,
            "title": "Введите номер(а) листов РД, на котором приведены технические решения, представленные на схеме, в формате 1, 2, 3…",
            "type": "text",
            "css_selector": "1688628271712",
            "required": True,
            "args": None
        },
        {
            "id": 10152,
            "template_point_id": 3935,
            "title": "Введите шифр и код проекта",
            "type": "text",
            "css_selector": "1665145601543",
            "required": True,
            "args": None
        },
        {
            "id": 10153,
            "template_point_id": 3936,
            "title": "ЛОТ №, Укажите 0 – для всех этапов кроме 25.2",
            "type": "text_options",
            "css_selector": "1748844432382",
            "required": True,
            "args": {
                "options": [
                    "0",
                    "1",
                    "2",
                    "3",
                    "4",
                    "5",
                    "6",
                    "7",
                    "8",
                    "9",
                    "10",
                    "11",
                    "12",
                    "13"
                ]
            }
        },
        {
            "id": 10154,
            "template_point_id": 3937,
            "title": "Дата отправки",
            "type": "date",
            "css_selector": "1666870743621",
            "required": True,
            "args": {
                "auto_now_add": True
            }
        },
        {
            "id": 10155,
            "template_point_id": 3938,
            "title": "Срок ответа (НЕ БОЛЕЕ 5 ДНЕЙ)",
            "type": "date",
            "css_selector": "1666879092268",
            "required": True,
            "args": {
                "auto_now_add": False
            }
        },
        {
            "id": 10156,
            "template_point_id": 3939,
            "title": "TEST_LOAD_Название ЗИ (Тип 1)",
            "type": "text",
            "css_selector": "1669896470611",
            "required": True,
            "args": None
        },
        {
            "id": 10157,
            "template_point_id": 3940,
            "title": "Количество листов в ЗИ (Тип 1)",
            "type": "text",
            "css_selector": "1669981164130",
            "required": True,
            "args": None
        },
        {
            "id": 10158,
            "template_point_id": 3941,
            "title": "В рамках решения вопросов ЗИ(тип 1), Подрядчик предлагает решение в виде эскиза с описанием",
            "type": "text",
            "css_selector": "1665145928703",
            "required": True,
            "args": None
        },
        {
            "id": 10159,
            "template_point_id": 3942,
            "title": "Оценка влияния на сроки",
            "type": "text",
            "css_selector": "1665145987360",
            "required": True,
            "args": None
        },
        {
            "id": 10160,
            "template_point_id": 3943,
            "title": "Выберите вариант ответа (ЗАПОЛНЯЕТСЯ ПРОЕКТИРОВЩИКОМ, ОБЯЗАТЕЛЬНО К ЗАПОЛНЕНИЮ)",
            "type": "text_options",
            "css_selector": "1683106973294",
            "required": False,
            "args": {
                "options": [
                    "Согласование(в т.ч. с комментариями)",
                    "Мотивированный отказ(нормативно или технически обоснованный)",
                    "Альтернативное решение"
                ]
            }
        },
        {
            "id": 10161,
            "template_point_id": 3944,
            "title": "Ответ на запрос (ЗАПОЛНЯЕТСЯ ПРОЕКТИРОВЩИКОМ, ОБЯЗАТЕЛЬНО К ЗАПОЛНЕНИЮ)",
            "type": "text",
            "css_selector": "1683106989783",
            "required": False,
            "args": None
        },
        {
            "id": 10162,
            "template_point_id": 3945,
            "title": "Список приложенных к запросу файлов (ПОЛЕ ДЛЯ ПОДРЯДЧИКА)",
            "type": "text",
            "css_selector": "1665146088026",
            "required": True,
            "args": None
        },
        {
            "id": 10163,
            "template_point_id": 3946,
            "title": "Список приложенных к ответу на запрос файлов (ПОЛЕ ДЛЯ ПРОЕКТИРОВЩИКА)",
            "type": "text",
            "css_selector": "1665146221367",
            "required": False,
            "args": None
        },
        {
            "id": 10164,
            "template_point_id": 3947,
            "title": "Подпись Ген.проектировщика ГППГ",
            "type": "signer",
            "css_selector": "1665146415267",
            "required": True,
            "args": {
                "is_blocked": True,
                "auto_now_add": False,
                "allowed_to_sign_users": [
                    {
                        "id": 1048653,
                        "profile": {
                            "first_name": "Евгений",
                            "middle_name": "Сергеевич",
                            "last_name": "Владимиров",
                            "company": {
                                "id": 1,
                                "title": "ЛИИС Инженерные решения",
                                "type": ""
                            },
                            "position": "Ведущий специалист по автотестированию"
                        },
                        "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
                    }
                ]
            }
        },
        {
            "id": 10165,
            "template_point_id": 3948,
            "title": "Подпись Ген. подрядчика ООО «ЦИСК»",
            "type": "signer",
            "css_selector": "1666181058259",
            "required": True,
            "args": {
                "is_blocked": True,
                "auto_now_add": False,
                "allowed_to_sign_users": [
                    {
                        "id": 1048653,
                        "profile": {
                            "first_name": "Евгений",
                            "middle_name": "Сергеевич",
                            "last_name": "Владимиров",
                            "company": {
                                "id": 1,
                                "title": "ЛИИС Инженерные решения",
                                "type": ""
                            },
                            "position": "Ведущий специалист по автотестированию"
                        },
                        "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
                    }
                ]
            }
        },
        {
            "id": 10166,
            "template_point_id": 3949,
            "title": "Подпись агента",
            "type": "signer",
            "css_selector": "1669981293507",
            "required": True,
            "args": {
                "is_blocked": True,
                "auto_now_add": False,
                "allowed_to_sign_users": [
                    {
                        "id": 1048653,
                        "profile": {
                            "first_name": "Евгений",
                            "middle_name": "Сергеевич",
                            "last_name": "Владимиров",
                            "company": {
                                "id": 1,
                                "title": "ЛИИС Инженерные решения",
                                "type": ""
                            },
                            "position": "Ведущий специалист по автотестированию"
                        },
                        "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
                    }
                ]
            }
        },
        {
            "id": 10167,
            "template_point_id": 3950,
            "title": "Субподрядчик (автор запроса)",
            "type": "user",
            "css_selector": "1696921019165",
            "required": True,
            "args": {
                "auto_now_add": True
            }
        },
        {
            "id": 10168,
            "template_point_id": 3951,
            "title": "Специалисты Проектного офиса",
            "type": "table",
            "css_selector": "1666879709013",
            "required": None,
            "args": {
                "columns": [
                    {
                        "col_type": "signer",
                        "required": True,
                        "col_title": "Специалисты Проектного офиса",
                        "is_blocked": True,
                        "auto_now_add": False,
                        "allowed_to_sign_users": [
                            {
                                "id": 1048653,
                                "profile": {
                                    "first_name": "Евгений",
                                    "middle_name": "Сергеевич",
                                    "last_name": "Владимиров",
                                    "company": {
                                        "id": 1,
                                        "title": "ЛИИС Инженерные решения",
                                        "type": ""
                                    },
                                    "position": "Ведущий специалист по автотестированию"
                                },
                                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
                            }
                        ]
                    }
                ],
                "numbering": False
            }
        },
        {
            "id": 10169,
            "template_point_id": 3952,
            "title": "Комментарий автора к исправлениям",
            "type": "text",
            "css_selector": "1696921356432",
            "required": False,
            "args": None
        },
        {
            "id": 10170,
            "template_point_id": 3953,
            "title": "Автор корректировок",
            "type": "signer",
            "css_selector": "1696921361509",
            "required": False,
            "args": {
                "is_blocked": True,
                "auto_now_add": False
            }
        },
        {
            "id": 10171,
            "template_point_id": 3954,
            "title": "Проверяющий корректировки специалист проектного офиса",
            "type": "signer",
            "css_selector": "1696921363439",
            "required": True,
            "args": {
                "is_blocked": True,
                "auto_now_add": False
            }
        },
        {
            "id": 10172,
            "template_point_id": 3955,
            "title": "Специалисты по направлению  ГППГ",
            "type": "table",
            "css_selector": "1666879979508",
            "required": None,
            "args": {
                "columns": [
                    {
                        "col_type": "signer",
                        "required": True,
                        "col_title": "Специалисты ГППГ",
                        "is_blocked": True,
                        "auto_now_add": False
                    }
                ],
                "numbering": False
            }
        },
        {
            "id": 10173,
            "template_point_id": 3956,
            "title": "Комментарий автора к исправлениям",
            "type": "text",
            "css_selector": "1696921623852",
            "required": False,
            "args": None
        },
        {
            "id": 10174,
            "template_point_id": 3957,
            "title": "Автор корректировок",
            "type": "signer",
            "css_selector": "1696921627092",
            "required": False,
            "args": {
                "is_blocked": True,
                "auto_now_add": False
            }
        },
        {
            "id": 10175,
            "template_point_id": 3958,
            "title": "Проверяющий корректировки ГППГ",
            "type": "signer",
            "css_selector": "1696921629440",
            "required": False,
            "args": {
                "is_blocked": True,
                "auto_now_add": False
            }
        },
        {
            "id": 10176,
            "template_point_id": 3959,
            "title": "Скан прикреплен",
            "type": "table",
            "css_selector": "1681475648612",
            "required": None,
            "args": {
                "columns": [
                    {
                        "col_type": "signer",
                        "required": True,
                        "col_title": "Скан прикреплен",
                        "is_blocked": True,
                        "auto_now_add": False
                    }
                ],
                "numbering": False
            }
        },
        {
            "id": 10177,
            "template_point_id": 3960,
            "title": "Номер акта о передачи",
            "type": "text",
            "css_selector": "1669994328369",
            "required": False,
            "args": None
        },
        {
            "id": 10178,
            "template_point_id": 3961,
            "title": "№ акта передачи закреплен",
            "type": "signer",
            "css_selector": "1669981488043",
            "required": True,
            "args": {
                "is_blocked": True,
                "auto_now_add": False,
                "allowed_to_sign_users": [
                    {
                        "id": 1048653,
                        "profile": {
                            "first_name": "Евгений",
                            "middle_name": "Сергеевич",
                            "last_name": "Владимиров",
                            "company": {
                                "id": 1,
                                "title": "ЛИИС Инженерные решения",
                                "type": ""
                            },
                            "position": "Ведущий специалист по автотестированию"
                        },
                        "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000"
                    }
                ]
            }
        }
    ],
    "admitted_users": {
        "editors": [
            {
                "id": 1048653,
                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000",
                "profile": {
                    "id": 1048653,
                    "first_name": "Евгений",
                    "middle_name": "Сергеевич",
                    "last_name": "Владимиров",
                    "image": None,
                    "company": {
                        "id": 1,
                        "title": "ЛИИС Инженерные решения",
                        "type": ""
                    },
                    "position": "Ведущий специалист по автотестированию"
                }
            }
        ],
        "watchers": [],
        "signers": [
            {
                "id": 1048653,
                "oid": "96b39cb1-e8a2-4dbd-9514-373ea216c000",
                "profile": {
                    "id": 1048653,
                    "first_name": "Евгений",
                    "middle_name": "Сергеевич",
                    "last_name": "Владимиров",
                    "image": None,
                    "company": {
                        "id": 1,
                        "title": "ЛИИС Инженерные решения",
                        "type": ""
                    },
                    "position": "Ведущий специалист по автотестированию"
                }
            }
        ]
    },
    "template": None,
    "title": "TEST_LOAD_SwiftCoin_70a72ca7-adfc-428d-84a8-7406c1dcc07f",
    "html_body": "<html lang=\"en\">\n<head>\n    <meta charset=\"UTF-8\">\n    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n    <title id=\"title\">{{ title }}</title>\n</head>\n<style>\n  body {\n    padding: 0;\n    width: fit-content;\n    line-height:20.72pt;\n  }\n  [data-orientation=\"portrait\"] {\n    width: 180mm;\n    margin: 0;\n    font-family: 'Times New Roman';\n    font-size: 14pt;\n  }\n  [data-orientation=\"portrait\"] .table {\n    width: 180mm;\n  }\n  [data-orientation=\"portrait\"] li table {\n    max-width: 169mm;\n  }\n  [data-orientation=\"portrait\"] div, [data-orientation=\"portrait\"] span {\n    min-height: 20.72pt;\n    width: 100%;\n    max-width: 180mm;\n  }\n  [data-orientation=\"portrait\"] figure,[data-orientation=\"portrait\"] img{\n    max-width: 180mm;\n  }\n  [data-orientation=\"landscape\"] {\n    width: 277mm;\n    margin: 0;\n    font-family: 'Times New Roman';\n    font-size: 14pt;\n  }\n  [data-orientation=\"landscape\"] .table {\n    width: 277mm;\n  }\n  [data-orientation=\"landscape\"] li table {\n    max-width: 266mm;\n  }\n  [data-orientation=\"landscape\"] div {\n    min-height: 20.72pt;\n    width: 100%;\n    max-width: 277mm;\n  }\n  [data-orientation=\"landscape\"] figure,[data-orientation=\"landscape\"] img{\n    max-width: 277mm;\n  }\n  h1 {\n    font-size: 20pt;\n    margin: 0;\n    text-transform: uppercase;\n  }\n  .text_underline {\n    text-decoration: underline;\n  }\n  p {\n    display: inline;\n  }\n  /* li {\n    margin-bottom: 10px;\n  } */\n  li span {\n    display: block;\n  }\n  ul{\n    margin-bottom:0;\n  }\n  .block {\n    margin: 20px;\n  }\n  table {\n    border: 1px solid black;\n    border-collapse: collapse;\n    width: 100%;\n    margin-top:1pt;\n  }\n  thead {\n    border-bottom: 1px solid black;\n  }\n  tr{\n    line-height:20.72pt;\n  }\n  th {\n    text-align: center;\n    font-weight: normal;\n  }\n  tr:not(:last-child) {\n    border-bottom: 1px solid black;\n  }\n  tr th:not(:last-child),\n  tr td:not(:last-child) {\n    border-right: 1px solid black;\n  }\n  tr,th,td{\n    line-height:20.72pt;\n  }\n  .template {\n    padding: 25px;\n    width: calc(16 * 38px);\n  }\n  .template-title {\n    text-align: center;\n  }\n  .template-title>span {\n    display: block;\n  }\n  .actions td:nth-child(1) {\n    text-align: center;\n  }\n  .actions td:nth-child(3),\n  .actions td:nth-child(4) {\n    text-align: center;\n    width: 20%;\n  }\n  .employees td:nth-child(2) {\n    text-align: center;\n  }\n  .signature img {\n    width: 80px;\n    vertical-align: middle;\n  }\n  i.position::after {\n    content: ' ';\n  }\n  figure {\n    margin-left: 0;\n    margin-top: 0;\n    margin-bottom:0;\n  }\n  img{\n    margin-top:1pt;\n  }\n  .disable{\n    display:none;\n  }\n  .enable{\n    display:initial;\n  }\n</style>\n\n<body>\n<div id=\"main-body\"> </div><div class=\"template-constructor\" data-orientation=\"portrait\"><div style=\"text-align:center\"> <p class=\"text enable\" id=\"1678789550776\" data-action=\"\">\n     \n</p></div><div style=\"text-align:center\">&#1047;&#1048; (&#1058;&#1080;&#1087; 1)</div><div><div class=\"table enable\" id=\"1669982305884\" data-action=\"\">\n        <table rules=\"none\" cellpadding=\"3\">\n            <thead>\n            <tr>\n                \n                \n                    <th>\n                        &#1069;&#1090;&#1072;&#1087;\n                    </th>\n                \n            </tr>\n            </thead>\n            <tbody>\n            \n                <tr>\n                    \n                    \n                    <td>\n                        \n                            \n                                <div class=\"text_options\">1</div>\n                            \n                        \n                    </td>\n                    \n                </tr>\n            \n            </tbody>\n        </table>\n</div></div><div><strong><span style=\"font-size:16pt;line-height:23.68pt\">&#1056;&#1072;&#1079;&#1076;&#1077;&#1083; </span></strong><p class=\"text-options enable\" id=\"1666871957626\" data-action=\"\">\n        &#1054;&#1041;&#1065;\n</p></div><div></div><div><strong>&#1069;&#1090;&#1072;&#1078; <p class=\"text enable\" id=\"1688628213467\" data-action=\"\">\n     \n</p></strong></div><div></div><div><strong>&#1053;&#1086;&#1084;&#1077;&#1088;(&#1072;) &#1083;&#1080;&#1089;&#1090;&#1086;&#1074; &#1086;&#1089;&#1085;&#1086;&#1074;&#1085;&#1086;&#1075;&#1086; &#1082;&#1086;&#1084;&#1087;&#1083;&#1077;&#1082;&#1090;&#1072; &#1056;&#1044; </strong><p class=\"text enable\" id=\"1688628271712\" data-action=\"\">\n     \n</p></div><div></div><div><span style=\"font-size:13pt;line-height:19.24pt\"><strong>&#1064;&#1080;&#1092;&#1088; &#1080; &#1082;&#1086;&#1076; &#1087;&#1088;&#1086;&#1077;&#1082;&#1090;&#1072;</strong> - <p class=\"text enable\" id=\"1665145601543\" data-action=\"\">\n     \n</p></span><strong><span style=\"font-size:14pt;line-height:20.72pt\">&#1051;&#1054;&#1058; &#8470; </span></strong><p class=\"text-options enable\" id=\"1748844432382\" data-action=\"\">\n        0\n</p></div><div><strong><span style=\"font-size:13pt;line-height:19.24pt\">&#1044;&#1072;&#1090;&#1072; &#1086;&#1090;&#1087;&#1088;&#1072;&#1074;&#1082;&#1080;<span class=\"date enable\" id=\"1666870743621\" data-action=\"\">\n    05.06.2025\n</span></span></strong></div><div><span style=\"font-size:13pt;line-height:19.24pt\"><strong>&#1054;&#1078;&#1080;&#1076;&#1072;&#1077;&#1084;&#1099;&#1081; &#1089;&#1088;&#1086;&#1082;</strong><span class=\"date enable\" id=\"1666879092268\" data-action=\"\">\n    10.06.2025\n</span></span></div><div></div><div><span style=\"font-size:13pt;line-height:19.24pt\"><strong>&#1053;&#1072;&#1079;&#1074;&#1072;&#1085;&#1080;&#1077; &#1058;&#1077;&#1093;&#1085;&#1080;&#1095;&#1077;&#1089;&#1082;&#1086;&#1075;&#1086; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103; </strong><p class=\"text enable\" id=\"1669896470611\" data-action=\"\">\n     \n</p><strong>&#1050;&#1086;&#1083;&#1080;&#1095;&#1077;&#1089;&#1090;&#1074;&#1086; &#1083;&#1080;&#1089;&#1090;&#1086;&#1074;</strong></span><p class=\"text enable\" id=\"1669981164130\" data-action=\"\">\n     \n</p></div><div><span style=\"font-size:10pt;line-height:14.8pt\"><i><u><strong>&#1042;&#1085;&#1080;&#1084;&#1072;&#1085;&#1080;&#1077;:</strong> &#1042; &#1088;&#1072;&#1084;&#1082;&#1072;&#1093; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103; &#1074;&#1086;&#1087;&#1088;&#1086;&#1089;&#1086;&#1074; &#1047;&#1048;(&#1090;&#1080;&#1087; 1), &#1055;&#1086;&#1076;&#1088;&#1103;&#1076;&#1095;&#1080;&#1082; &#1087;&#1088;&#1077;&#1076;&#1083;&#1072;&#1075;&#1072;&#1077;&#1090; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1077; &#1074; &#1074;&#1080;&#1076;&#1077; &#1101;&#1089;&#1082;&#1080;&#1079;&#1072; &#1089; &#1086;&#1087;&#1080;&#1089;&#1072;&#1085;&#1080;&#1077;&#1084;</u></i></span></div><div><span style=\"font-size:13pt;line-height:19.24pt\"><strong>&#1057;&#1086;&#1076;&#1077;&#1088;&#1078;&#1072;&#1085;&#1080;&#1077; &#1079;&#1072;&#1087;&#1088;&#1086;&#1089;&#1072;: </strong><p class=\"text enable\" id=\"1665145928703\" data-action=\"\">\n     \n</p></span></div><div><span style=\"font-size:10pt;line-height:14.8pt\"><i><u><strong>&#1042;&#1085;&#1080;&#1084;&#1072;&#1085;&#1080;&#1077;:</strong> &#1055;&#1086;&#1076;&#1088;&#1103;&#1076;&#1095;&#1080;&#1082; &#1085;&#1077; &#1087;&#1088;&#1077;&#1076;&#1086;&#1089;&#1090;&#1072;&#1074;&#1083;&#1103;&#1077;&#1090; &#1088;&#1072;&#1089;&#1095;&#1077;&#1090;&#1099;, &#1085;&#1072;&#1087;&#1088;&#1080;&#1084;&#1077;&#1088;, &#1087;&#1086;&#1083;&#1085;&#1099;&#1081; &#1087;&#1077;&#1088;&#1077;&#1088;&#1072;&#1089;&#1095;&#1105;&#1090; &#1080;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1086;&#1081; &#1089;&#1080;&#1089;&#1090;&#1077;&#1084;&#1099;</u></i></span></div><div></div><div><strong>&#1054;&#1094;&#1077;&#1085;&#1082;&#1072; &#1074;&#1083;&#1080;&#1103;&#1085;&#1080;&#1103; &#1085;&#1072; &#1089;&#1088;&#1086;&#1082;&#1080;:</strong><span style=\"font-size:13pt;line-height:19.24pt\"><p class=\"text enable\" id=\"1665145987360\" data-action=\"\">\n     \n</p></span></div><div></div><div><strong>&#1054;&#1090;&#1074;&#1077;&#1090; &#1085;&#1072; &#1079;&#1072;&#1087;&#1088;&#1086;&#1089; (&#1089;&#1086;&#1075;&#1083;&#1072;&#1089;&#1086;&#1074;&#1072;&#1085;&#1080;&#1077;):</strong><p class=\"text-options enable\" id=\"1683106973294\" data-action=\"\">\n        &#1057;&#1086;&#1075;&#1083;&#1072;&#1089;&#1086;&#1074;&#1072;&#1085;&#1080;&#1077;(&#1074; &#1090;.&#1095;. &#1089; &#1082;&#1086;&#1084;&#1084;&#1077;&#1085;&#1090;&#1072;&#1088;&#1080;&#1103;&#1084;&#1080;)\n</p></div><div><p class=\"text enable\" id=\"1683106989783\" data-action=\"\">\n     \n</p></div><div><i><u><span style=\"font-size:10pt;line-height:14.8pt\"><strong>&#1042;&#1085;&#1080;&#1084;&#1072;&#1085;&#1080;&#1077;:</strong></span></u></i> <i><u><span style=\"font-size:10pt;line-height:14.8pt\"><strong>&#171;&#1053;&#1072;&#1087;&#1086;&#1084;&#1080;&#1085;&#1072;&#1077;&#1084;, &#1095;&#1090;&#1086; &#1087;&#1086;&#1076;&#1087;&#1080;&#1089;&#1072;&#1085;&#1080;&#1077; &#1043;&#1077;&#1085;&#1077;&#1088;&#1072;&#1083;&#1100;&#1085;&#1099;&#1084; &#1055;&#1088;&#1086;&#1077;&#1082;&#1090;&#1080;&#1088;&#1086;&#1074;&#1097;&#1080;&#1082;&#1086;&#1084; &#1085;&#1072;&#1089;&#1090;&#1086;&#1103;&#1097;&#1077;&#1075;&#1086; &#1047;&#1048;, &#1087;&#1086;&#1076;&#1090;&#1074;&#1077;&#1088;&#1078;&#1076;&#1072;&#1077;&#1090; &#1089;&#1086;&#1073;&#1083;&#1102;&#1076;&#1077;&#1085;&#1080;&#1077; &#1087;&#1091;&#1085;&#1082;&#1090;&#1072; 3.6 &#1056;&#1077;&#1075;&#1083;&#1072;&#1084;&#1077;&#1085;&#1090;&#1072; &#1042;&#1079;&#1072;&#1080;&#1084;&#1086;&#1076;&#1077;&#1081;&#1089;&#1090;&#1074;&#1080;&#1103; &#1057;&#1090;&#1086;&#1088;&#1086;&#1085;.&#187;</strong></span></u></i></div><div></div><div><strong><span style=\"font-size:13pt;line-height:19.24pt\">&#1057;&#1087;&#1080;&#1089;&#1086;&#1082; &#1087;&#1088;&#1080;&#1083;&#1072;&#1075;&#1072;&#1077;&#1084;&#1099;&#1093; &#1092;&#1072;&#1081;&#1083;&#1086;&#1074; &#1086;&#1090; &#1086;&#1090;&#1087;&#1088;&#1072;&#1074;&#1080;&#1090;&#1077;&#1083;&#1103; &#1079;&#1072;&#1087;&#1088;&#1086;&#1089;&#1072;:</span></strong></div><div><p class=\"text enable\" id=\"1665146088026\" data-action=\"\">\n     \n</p></div><div><strong><span style=\"font-size:13pt;line-height:19.24pt\">&#1057;&#1087;&#1080;&#1089;&#1086;&#1082; &#1087;&#1088;&#1080;&#1083;&#1072;&#1075;&#1072;&#1077;&#1084;&#1099;&#1093; &#1092;&#1072;&#1081;&#1083;&#1086;&#1084; &#1076;&#1083;&#1103; &#1086;&#1090;&#1074;&#1077;&#1090;&#1072; &#1085;&#1072; &#1079;&#1072;&#1087;&#1088;&#1086;&#1089;:</span></strong></div><div><p class=\"text enable\" id=\"1665146221367\" data-action=\"\">\n     \n</p></div><div></div><div>&#1043;&#1077;&#1085;&#1077;&#1088;&#1072;&#1083;&#1100;&#1085;&#1099;&#1081; &#1087;&#1088;&#1086;&#1077;&#1082;&#1090;&#1080;&#1088;&#1086;&#1074;&#1097;&#1080;&#1082;: <span class=\"signer enable\" id=\"1665146415267\" data-action=\"\">\n    <a href=\"/profile/1048653\" style=\"white-space: nowrap; font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n        <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n        <i> &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103;</i>\n        <i>&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095; </i>\n    </a>\n</span></div><div>&#1043;&#1077;&#1085;&#1077;&#1088;&#1072;&#1083;&#1100;&#1085;&#1099;&#1081; &#1087;&#1086;&#1076;&#1088;&#1103;&#1076;&#1095;&#1080;&#1082;: <span class=\"signer enable\" id=\"1666181058259\" data-action=\"\">\n    <a href=\"/profile/1048653\" style=\"white-space: nowrap; font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n        <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n        <i> &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103;</i>\n        <i>&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095; </i>\n    </a>\n</span></div><div>&#1040;&#1075;&#1077;&#1085;&#1090;: <span class=\"signer enable\" id=\"1669981293507\" data-action=\"\">\n    <a href=\"/profile/1048653\" style=\"white-space: nowrap; font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n        <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n        <i> &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103;</i>\n        <i>&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095; </i>\n    </a>\n</span></div><div></div><div>&#1057;&#1091;&#1073;&#1087;&#1086;&#1076;&#1088;&#1103;&#1076;&#1095;&#1080;&#1082;: <span class=\"user enable\" id=\"1696921019165\" data-action=\"\">\n    <a href=\"/profile/1048653\" style=\"white-space: nowrap; font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n        <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n        <i> &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103;</i>\n        <i>&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095;</i>\n    </a>\n</span>\n</div><div></div><div>&#1054;&#1090;&#1074;&#1077;&#1090;&#1089;&#1090;&#1074;&#1077;&#1085;&#1085;&#1099;&#1077; &#1057;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090;&#1099; &#1055;&#1088;&#1086;&#1077;&#1082;&#1090;&#1085;&#1086;&#1075;&#1086; &#1086;&#1092;&#1080;&#1089;&#1072;:</div><div><div class=\"table enable\" id=\"1666879709013\" data-action=\"\">\n        <table rules=\"none\" cellpadding=\"3\">\n            <thead>\n            <tr>\n                \n                \n                    <th>\n                        &#1057;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090;&#1099; &#1055;&#1088;&#1086;&#1077;&#1082;&#1090;&#1085;&#1086;&#1075;&#1086; &#1086;&#1092;&#1080;&#1089;&#1072;\n                    </th>\n                \n            </tr>\n            </thead>\n            <tbody>\n            \n                <tr>\n                    \n                    \n                    <td>\n                        \n                            \n                                \n                                \n                                \n                                    <span class=\"signer signature text_underline\" id=\"1666879709013-signer-0-0\">\n    <a href=\"/profile/1048653\" style=\"font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n        <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n        <i>  &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103; </i>\n    <i>&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095;\n        \n            <img src=\"https://simple-solution.liis.su/storage/simple-solution-prod/presentation/images/signature_stamps/stamp_userid_1048653_date_2025-06-06.png\">\n        \n    </i></a>\n</span>\n                                \n                            \n                        \n                    </td>\n                    \n                </tr>\n            \n            </tbody>\n        </table>\n</div></div><div></div><div>&#1042;&#1085;&#1077;&#1089;&#1077;&#1085;&#1080;&#1077; &#1076;&#1086;&#1088;&#1072;&#1073;&#1086;&#1090;&#1086;&#1082;: </div><div>&#1040;&#1074;&#1090;&#1086;&#1088; <p class=\"text enable\" id=\"1696921356432\" data-action=\"\">\n     \n</p></div><div><span class=\"signer signature text_underline\" id=\"1696921361509\">\n    <a href=\"/profile/1048653\" style=\"font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n        <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n        <i>  &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103; </i>\n    <i>&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095;\n        \n            <img src=\"https://simple-solution.liis.su/storage/simple-solution-prod/presentation/images/signature_stamps/stamp_userid_1048653_date_2025-06-06.png\">\n        \n    </i></a>\n</span></div><div>&#1055;&#1088;&#1086;&#1074;&#1077;&#1088;&#1103;&#1102;&#1097;&#1080;&#1081; &#1087;&#1088;&#1086;&#1077;&#1082;&#1090;&#1085;&#1086;&#1075;&#1086; &#1086;&#1092;&#1080;&#1089;&#1072;<span class=\"signer signature text_underline\" id=\"1696921363439\">\n    <a href=\"/profile/1048653\" style=\"font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n        <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n        <i>  &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103; </i>\n    <i>&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095;\n        \n            <img src=\"https://simple-solution.liis.su/storage/simple-solution-prod/presentation/images/signature_stamps/stamp_userid_1048653_date_2025-06-06.png\">\n        \n    </i></a>\n</span></div><div></div><div>&#1054;&#1090;&#1074;&#1077;&#1090;&#1089;&#1090;&#1074;&#1077;&#1085;&#1085;&#1099;&#1077; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090;&#1099; &#1043;&#1055;&#1055;&#1043;:</div><div><div class=\"table enable\" id=\"1666879979508\" data-action=\"\">\n        <table rules=\"none\" cellpadding=\"3\">\n            <thead>\n            <tr>\n                \n                \n                    <th>\n                        &#1057;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090;&#1099; &#1043;&#1055;&#1055;&#1043;\n                    </th>\n                \n            </tr>\n            </thead>\n            <tbody>\n            \n                <tr>\n                    \n                    \n                    <td>\n                        \n                            \n                                \n                                \n                                \n                                    <div class=\"signer\" id=\"1666879979508-signer-0-0\" data-action=\"\">\n                                        <a href=\"/profile/1048653\" style=\"font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n                                            <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n                                            <i> &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103;</i>\n                                        <i style=\"white-space: nowrap\">&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095; </i>\n                                        </a>\n                                    </div>\n                                \n                            \n                        \n                    </td>\n                    \n                </tr>\n            \n            </tbody>\n        </table>\n</div></div><div></div><div>&#1042;&#1085;&#1077;&#1089;&#1077;&#1085;&#1080;&#1077; &#1076;&#1086;&#1088;&#1072;&#1073;&#1086;&#1090;&#1086;&#1082;: </div><div>&#1040;&#1074;&#1090;&#1086;&#1088;<p class=\"text enable\" id=\"1696921623852\" data-action=\"\">\n     \n</p></div><div><span class=\"signer enable\" id=\"1696921627092\" data-action=\"\">\n    <a href=\"/profile/1048653\" style=\"white-space: nowrap; font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n        <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n        <i> &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103;</i>\n        <i>&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095; </i>\n    </a>\n</span></div><div>&#1055;&#1088;&#1086;&#1074;&#1077;&#1088;&#1103;&#1102;&#1097;&#1080;&#1081; &#1043;&#1055;&#1055;&#1043;<span class=\"signer enable\" id=\"1696921629440\" data-action=\"\">\n    <a href=\"/profile/1048653\" style=\"white-space: nowrap; font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n        <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n        <i> &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103;</i>\n        <i>&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095; </i>\n    </a>\n</span></div><div></div><div> &#1057;&#1082;&#1072;&#1085; &#1087;&#1088;&#1080;&#1082;&#1088;&#1077;&#1087;&#1083;&#1077;&#1085;<div class=\"table enable\" id=\"1681475648612\" data-action=\"\">\n        <table rules=\"none\" cellpadding=\"3\">\n            <thead>\n            <tr>\n                \n                \n                    <th>\n                        &#1057;&#1082;&#1072;&#1085; &#1087;&#1088;&#1080;&#1082;&#1088;&#1077;&#1087;&#1083;&#1077;&#1085;\n                    </th>\n                \n            </tr>\n            </thead>\n            <tbody>\n            \n                <tr>\n                    \n                    \n                    <td>\n                        \n                            \n                                \n                                \n                                \n                                    <div class=\"signer\" id=\"1681475648612-signer-0-0\" data-action=\"\">\n                                        <a href=\"/profile/1048653\" style=\"font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n                                            <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n                                            <i> &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103;</i>\n                                        <i style=\"white-space: nowrap\">&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095; </i>\n                                        </a>\n                                    </div>\n                                \n                            \n                        \n                    </td>\n                    \n                </tr>\n            \n            </tbody>\n        </table>\n</div></div><div> &#8470; &#1072;&#1082;&#1090;&#1072; &#1086; &#1087;&#1077;&#1088;&#1077;&#1076;&#1072;&#1095;&#1080; <p class=\"text enable\" id=\"1669994328369\" data-action=\"\">\n     \n</p></div><div> <span class=\"signer enable\" id=\"1669981488043\" data-action=\"\">\n    <a href=\"/profile/1048653\" style=\"white-space: nowrap; font-size: 14px; font-family: 'Times New Roman'; font-weight: normal\">\n        <i class=\"position\">&#1042;&#1077;&#1076;&#1091;&#1097;&#1080;&#1081; &#1089;&#1087;&#1077;&#1094;&#1080;&#1072;&#1083;&#1080;&#1089;&#1090; &#1087;&#1086; &#1072;&#1074;&#1090;&#1086;&#1090;&#1077;&#1089;&#1090;&#1080;&#1088;&#1086;&#1074;&#1072;&#1085;&#1080;&#1102;</i>\n        <i> &#1051;&#1048;&#1048;&#1057; &#1048;&#1085;&#1078;&#1077;&#1085;&#1077;&#1088;&#1085;&#1099;&#1077; &#1088;&#1077;&#1096;&#1077;&#1085;&#1080;&#1103;</i>\n        <i>&#1042;&#1083;&#1072;&#1076;&#1080;&#1084;&#1080;&#1088;&#1086;&#1074; &#1045;&#1074;&#1075;&#1077;&#1085;&#1080;&#1081; &#1057;&#1077;&#1088;&#1075;&#1077;&#1077;&#1074;&#1080;&#1095; </i>\n    </a>\n</span> </div></div>\n\n</body>\n</html>",
    "free_actions_order": False,
    "actions_order": [
        {
            "css_selector": "1666879709013",
            "columns_order": [
                {
                    "status": "Есть комм.ГПЛ",
                    "position": 0
                }
            ]
        },
        {
            "status": "Есть ответ Автора",
            "css_selector": "1696921361509"
        },
        {
            "status": "На оценке ГППГ",
            "css_selector": "1696921363439"
        },
        {
            "css_selector": "1666879979508",
            "columns_order": [
                {
                    "status": "Есть ответ ГППГ",
                    "position": 0
                }
            ]
        },
        {
            "status": "Оценка исправлений",
            "css_selector": "1696921627092"
        },
        {
            "status": "Ждет согл. ГППГ",
            "css_selector": "1696921629440"
        },
        {
            "status": "Ждет согл. ГПЛ",
            "css_selector": "1665146415267"
        },
        {
            "status": "Ждет согл. Агента",
            "css_selector": "1666181058259"
        },
        {
            "status": "Ждет скан",
            "css_selector": "1669981293507"
        },
        {
            "css_selector": "1681475648612",
            "columns_order": [
                {
                    "status": "Скан прикреплен",
                    "position": 0
                }
            ]
        },
        {
            "status": "№Акта присвоен",
            "css_selector": "1669981488043"
        }
    ],
    "date_create": "2025-06-05T17:04:43.018352",
    "date_update": "2025-06-06T13:08:27.941621",
    "is_approved": False,
    "is_not_negotiated": False,
    "is_rejected": False,
    "status": "На оценке ГППГ",
    "rejection_reason": None,
    "points": [
        {
            "data": "",
            "template_type": 3930
        },
        {
            "data": [
                [
                    "1"
                ]
            ],
            "template_type": 3931
        },
        {
            "data": "ОБЩ",
            "template_type": 3932
        },
        {
            "data": "",
            "template_type": 3933
        },
        {
            "data": "",
            "template_type": 3934
        },
        {
            "data": "",
            "template_type": 3935
        },
        {
            "data": "0",
            "template_type": 3936
        },
        {
            "data": "2025-06-05",
            "template_type": 3937
        },
        {
            "data": "2025-06-10",
            "template_type": 3938
        },
        {
            "data": "",
            "template_type": 3939
        },
        {
            "data": "",
            "template_type": 3940
        },
        {
            "data": "",
            "template_type": 3941
        },
        {
            "data": "",
            "template_type": 3942
        },
        {
            "data": "Согласование(в т.ч. с комментариями)",
            "template_type": 3943
        },
        {
            "data": "",
            "template_type": 3944
        },
        {
            "data": "",
            "template_type": 3945
        },
        {
            "data": "",
            "template_type": 3946
        },
        {
            "data": 1048653,
            "template_type": 3947
        },
        {
            "data": 1048653,
            "template_type": 3948
        },
        {
            "data": 1048653,
            "template_type": 3949
        },
        {
            "data": 1048653,
            "template_type": 3950
        },
        {
            "data": [
                [
                    1048653
                ]
            ],
            "template_type": 3951
        },
        {
            "data": "",
            "template_type": 3952
        },
        {
            "data": 1048653,
            "template_type": 3953
        },
        {
            "data": 1048653,
            "template_type": 3954
        },
        {
            "data": [
                [
                    1048653
                ]
            ],
            "template_type": 3955
        },
        {
            "data": "",
            "template_type": 3956
        },
        {
            "data": 1048653,
            "template_type": 3957
        },
        {
            "data": 1048653,
            "template_type": 3958
        },
        {
            "data": [
                [
                    1048653
                ]
            ],
            "template_type": 3959
        },
        {
            "data": "",
            "template_type": 3960
        },
        {
            "data": 1048653,
            "template_type": 3961
        }
    ],
    "project": 15,
    "is_pinned": False
}






get_obj = GetDocumentResponse(**response_get)
document_data = DocumentData.build_approve_document_request(get_obj)
print(document_data)
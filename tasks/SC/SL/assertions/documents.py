from config import logger
from http_clients.monolith.models import DocumentResponse, DocumentPayload, GetDocumentResponse, TemplateResponse, \
    GetTemplateResponse, TemplateRequest


class DocumentAssertions:

    def __init__(self,
                 response: GetDocumentResponse,
                 payload: DocumentPayload = None):
        self.response = response
        self.payload = payload

    def actual_stage(self, index_signer):
        """
        index_signer - ожидаемая очередность подписания пользователя при создании документа
        """
        list_actions_id = [
            action_resp.id
            for action, action_resp in zip(self.response.actions_order, self.response.actions)
            if action_resp.css_selector == action.css_selector
        ]

        assert (
                self.response.actual_stage == list_actions_id[index_signer]
        ), f"Expected stage: {list_actions_id[index_signer]}, but got: {self.response.actual_stage}"

    def _assertions_admitted_users(self):
        editor_ids_from_response = [user.id for user in self.response.admitted_users.editors]

        watcher_ids_from_response = [
            user.id for user in self.response.admitted_users.watchers
        ]
        assert set(self.payload.admitted_users.editors) == set(editor_ids_from_response)
        assert set(self.payload.admitted_users.watchers) == set(watcher_ids_from_response)

    def payload_in_response(
            self,
    ):
        self._assertions_admitted_users()
        assert self.payload.template == self.response.template.id
        assert self.payload.project == self.response.project
        assert self.payload.title == self.response.title


class DocumentTemplateAssert:
    def __init__(self,
                 document: GetDocumentResponse,
                 template: TemplateResponse):
        self.document = document
        self.template = template

    def _compare_ids(self, template_item, document_item, index):
        """
        Сравнение id и template_point_id
        """
        assert template_item.id == document_item.template_point_id, f'ID doesnt match at index {index}'

    def _compare_items(self, template_item, document_item, index):
        attributes_to_compare = ("title", "type", "css_selector", "required")

        for attr in attributes_to_compare:
            if not hasattr(template_item, attr) or not hasattr(document_item, attr):
                raise AssertionError(
                    f"Attribute '{attr}' is missing in one of the items at index {index}"
                )

            template_value = getattr(template_item, attr)
            document_value = getattr(document_item, attr)
            assert template_value == document_value, f'"{attr}" doesnt match at index {index}'

    # def form_data_response_template_eql_doc(self):
    #     assert len(self.template.form_data) == len(self.document.form_data)
    #
    #     for index, template_item in enumerate(self.template.form_data):
    #         document_item = self.document.form_data[index]
    #         self._compare_ids(
    #             template_item=template_item,
    #             document_item=document_item,
    #             index=index,
    #         )
    #         self._compare_items(template_item, document_item, index)

    def form_data_response_template_eql_doc(self):
        # Проверяем длину
        assert len(self.template.form_data) == len(self.document.form_data), (
            f"Form data length mismatch: template has {len(self.template.form_data)} items, "
            f"document has {len(self.document.form_data)} items"
        )

        # Собираем все данные для анализа
        template_data = []
        document_data = []
        mismatches = []

        for index, (template_item, document_item) in enumerate(zip(self.template.form_data, self.document.form_data)):
            template_info = {
                'index': index,
                'id': template_item.id,
                'title': getattr(template_item, 'title', 'N/A'),
                'type': getattr(template_item, 'type', 'N/A')
            }

            document_info = {
                'index': index,
                'template_point_id': document_item.template_point_id,
                'title': getattr(document_item, 'title', 'N/A'),
                'type': getattr(document_item, 'type', 'N/A')
            }

            template_data.append(template_info)
            document_data.append(document_info)

            if template_item.id != document_item.template_point_id:
                mismatches.append({
                    'index': index,
                    'expected': template_item.id,
                    'actual': document_item.template_point_id,
                    'template_title': getattr(template_item, 'title', 'N/A'),
                    'document_title': getattr(document_item, 'title', 'N/A')
                })

        # Если есть несовпадения ID, выводим всю информацию
        if mismatches:
            error_parts = [
                f"Found {len(mismatches)} ID mismatch(es) in form_data:",
                "",
                "EXPECTED (Template IDs):",
            ]

            for item in template_data:
                error_parts.append(
                    f"  [{item['index']}] ID: {item['id']}, Title: '{item['title']}', Type: {item['type']}")

            error_parts.extend([
                "",
                "ACTUAL (Document template_point_ids):",
            ])

            for item in document_data:
                error_parts.append(
                    f"  [{item['index']}] ID: {item['template_point_id']}, Title: '{item['title']}', Type: {item['type']}")

            error_parts.extend([
                "",
                "MISMATCHES:",
            ])

            for mismatch in mismatches:
                error_parts.append(
                    f"  Index {mismatch['index']}: expected {mismatch['expected']}, got {mismatch['actual']} "
                    f"(template: '{mismatch['template_title']}' vs document: '{mismatch['document_title']}')"
                )

            raise AssertionError("\n".join(error_parts))

        # Если ID совпадают, проверяем остальные атрибуты
        for index, (template_item, document_item) in enumerate(zip(self.template.form_data, self.document.form_data)):
            self._compare_items(template_item, document_item, index)


class TemplateAssertions:
    def __init__(self,
                 request: TemplateRequest,
                 get_response: GetTemplateResponse):
        self.request = request
        self.response = get_response

    def _compare_basic_fields(self):
        """Проверяем основные поля шаблона"""
        assert self.request.template_name == self.response.template_name, (
            f"Template name mismatch: expected '{self.request.template_name}', "
            f"got '{self.response.template_name}'"
        )

        assert self.request.project == self.response.project, (
            f"Project mismatch: expected {self.request.project}, got {self.response.project}"
        )

        assert self.request.html_body == self.response.html_body, (
            "HTML body mismatch"
        )

        assert self.request.free_actions_order == self.response.free_actions_order, (
            f"Free actions order mismatch: expected {self.request.free_actions_order}, "
            f"got {self.response.free_actions_order}"
        )

    def _compare_attachments(self):
        """Сравниваем attachments"""
        assert len(self.request.attachments) == len(self.response.attachments), (
            f"Attachments count mismatch: expected {len(self.request.attachments)}, "
            f"got {len(self.response.attachments)}"
        )

        for index, (req_attachment, resp_attachment) in enumerate(
                zip(self.request.attachments, self.response.attachments)
        ):
            assert req_attachment.title == resp_attachment.title, (
                f"Attachment title mismatch at index {index}: "
                f"expected '{req_attachment.title}', got '{resp_attachment.title}'"
            )

            assert req_attachment.required == resp_attachment.required, (
                f"Attachment required mismatch at index {index}: "
                f"expected {req_attachment.required}, got {resp_attachment.required}"
            )

    def _compare_actions_order(self):
        """Сравниваем actions_order"""
        assert len(self.request.actions_order) == len(self.response.actions_order), (
            f"Actions order count mismatch: expected {len(self.request.actions_order)}, "
            f"got {len(self.response.actions_order)}"
        )

        for index, (req_action, resp_action) in enumerate(
                zip(self.request.actions_order, self.response.actions_order)
        ):
            assert req_action.css_selector == resp_action.css_selector, (
                f"Action css_selector mismatch at index {index}: "
                f"expected '{req_action.css_selector}', got '{resp_action.css_selector}'"
            )

    def _compare_admitted_users(self):
        """Сравниваем admitted_users"""
        req_editors = set(self.request.admitted_users.editors)
        resp_editors = set(user.id for user in self.response.admitted_users.editors)

        assert req_editors == resp_editors, (
            f"Editors mismatch: expected {req_editors}, got {resp_editors}"
        )

        req_watchers = set(self.request.admitted_users.watchers)
        resp_watchers = set(user.id for user in self.response.admitted_users.watchers)

        assert req_watchers == resp_watchers, (
            f"Watchers mismatch: expected {req_watchers}, got {resp_watchers}"
        )

    def _compare_form_data_ids_and_order(self):
        """Проверяем порядок и ID form_data аналогично DocumentTemplateAssert"""
        assert len(self.request.form_data) == len(self.response.form_data), (
            f"Form data length mismatch: request has {len(self.request.form_data)} items, "
            f"response has {len(self.response.form_data)} items"
        )

        # Собираем данные для детального сравнения
        request_data = []
        response_data = []
        mismatches = []

        for index, (req_item, resp_item) in enumerate(zip(self.request.form_data, self.response.form_data)):
            request_info = {
                'index': index,
                'css_selector': req_item.css_selector,
                'title': req_item.title,
                'type': req_item.type,
                'required': getattr(req_item, 'required', None)
            }

            response_info = {
                'index': index,
                'id': resp_item.id,
                'css_selector': resp_item.css_selector,
                'title': resp_item.title,
                'type': resp_item.type,
                'required': getattr(resp_item, 'required', None)
            }

            request_data.append(request_info)
            response_data.append(response_info)

            # Проверяем соответствие полей (кроме ID, которого нет в request)
            if (req_item.css_selector != resp_item.css_selector or
                    req_item.title != resp_item.title or
                    req_item.type != resp_item.type or
                    getattr(req_item, 'required', None) != getattr(resp_item, 'required', None)):
                mismatches.append({
                    'index': index,
                    'field_mismatches': self._get_field_mismatches(req_item, resp_item)
                })

        # Если есть несовпадения, выводим детальную информацию
        if mismatches:
            error_parts = [
                f"Found {len(mismatches)} field mismatch(es) in form_data:",
                "",
                "REQUEST (form_data):",
            ]

            for item in request_data:
                error_parts.append(
                    f"  [{item['index']}] CSS: '{item['css_selector']}', Title: '{item['title']}', "
                    f"Type: {item['type']}, Required: {item['required']}"
                )

            error_parts.extend([
                "",
                "RESPONSE (form_data):",
            ])

            for item in response_data:
                error_parts.append(
                    f"  [{item['index']}] ID: {item['id']}, CSS: '{item['css_selector']}', "
                    f"Title: '{item['title']}', Type: {item['type']}, Required: {item['required']}"
                )

            error_parts.extend([
                "",
                "MISMATCHES:",
            ])

            for mismatch in mismatches:
                error_parts.append(f"  Index {mismatch['index']}: {mismatch['field_mismatches']}")

            raise AssertionError("\n".join(error_parts))

    def _get_field_mismatches(self, req_item, resp_item):
        """Получаем список несовпадающих полей"""
        mismatches = []

        if req_item.css_selector != resp_item.css_selector:
            mismatches.append(f"css_selector: '{req_item.css_selector}' != '{resp_item.css_selector}'")

        if req_item.title != resp_item.title:
            mismatches.append(f"title: '{req_item.title}' != '{resp_item.title}'")

        if req_item.type != resp_item.type:
            mismatches.append(f"type: '{req_item.type}' != '{resp_item.type}'")

        req_required = getattr(req_item, 'required', None)
        resp_required = getattr(resp_item, 'required', None)
        if req_required != resp_required:
            mismatches.append(f"required: {req_required} != {resp_required}")

        return ", ".join(mismatches)

    def _compare_form_data_detailed(self):
        """Детальное сравнение каждого элемента form_data"""
        for index, (req_item, resp_item) in enumerate(zip(self.request.form_data, self.response.form_data)):
            # Основные поля
            assert req_item.css_selector == resp_item.css_selector, (
                f"ID TEMPLATE {self.response.id}"
                f"CSS selector mismatch at index {index}: "
                f"expected '{req_item.css_selector}', got '{resp_item.css_selector}'"
            )

            assert req_item.title == resp_item.title, (
                f"Title mismatch at index {index}: "
                f"expected '{req_item.title}', got '{resp_item.title}'"
            )

            assert req_item.type == resp_item.type, (
                f"Type mismatch at index {index}: "
                f"expected '{req_item.type}', got '{resp_item.type}'"
            )

            req_required = getattr(req_item, 'required', None)
            resp_required = getattr(resp_item, 'required', None)
            assert req_required == resp_required, (
                f"Required mismatch at index {index}: "
                f"expected {req_required}, got {resp_required}"
            )

    def compare_payload_in_get_response(self):
        """Основной метод для сравнения request payload с get response"""
        # Сравниваем основные поля
        self._compare_basic_fields()

        # Сравниваем attachments
        self._compare_attachments()

        # Сравниваем actions_order
        self._compare_actions_order()

        # Сравниваем admitted_users
        self._compare_admitted_users()

        # Сравниваем form_data с детальным выводом ошибок
        self._compare_form_data_ids_and_order()

    def compare_form_data_order_only(self):
        """Метод только для проверки порядка form_data (аналог form_data_response_template_eql_doc)"""
        self._compare_form_data_ids_and_order()

    def compare_form_data_detailed(self):
        """Метод для детального сравнения form_data без вывода всех данных при ошибке"""
        assert len(self.request.form_data) == len(self.response.form_data), (
            f"Form data {self.response.id} mismatch: request has {len(self.request.form_data)} items, "
            f"response has {len(self.response.form_data)} items"
        )

        self._compare_form_data_detailed()
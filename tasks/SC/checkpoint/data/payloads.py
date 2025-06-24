from http_clients.monolith.models import TemplateRequest
from tasks.SC.SL.data.payloads import PrepareDocumentData


class DocumentCheckpoint:
    template_dict = {
        "template_name": "test_load_signer1",
        "project": 15,
        "html_body": "<div class=\"template-constructor\" data-orientation=\"portrait\"><div><span data-type=\"signer\" id=\"1750329172423\"> Подписант </span><span data-type=\"access_pass\" id=\"1750329175024\"> Пропуск </span></div></div>",
        "attachments": [],
        "form_data": [
            {
                "css_selector": "1750329172423",
                "title": "signer",
                "type": "signer",
                "required": True,
                "args": {
                    "auto_now_add": True,
                    "is_blocked": True
                }
            },
            {
                "css_selector": "1750329175024",
                "title": "propusk",
                "type": "access_pass",
                "required": True
            }
        ],
        "free_actions_order": False,
        "category": None,
        "admitted_users": {
            "editors": [],
            "watchers": []
        },
        "actions_order": [
            {
                "css_selector": "1750329172423",
                "status": "Согласован"
            }
        ]
    }
    template = TemplateRequest(**template_dict)

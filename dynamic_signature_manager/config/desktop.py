from frappe import _


def get_data():
    return [
        {
            "module_name": "Dynamic Signature Manager",
            "category": "Modules",
            "label": _("Dynamic Signature Manager"),
            "color": "blue",
            "icon": "octicon octicon-pencil",
            "type": "module",
            "description": _("Configure reusable document signatures."),
        }
    ]

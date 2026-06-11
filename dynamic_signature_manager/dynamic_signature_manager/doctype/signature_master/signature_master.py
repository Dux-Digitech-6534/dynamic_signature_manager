import frappe
from frappe.model.document import Document


class SignatureMaster(Document):
    def validate(self):
        self.validate_signature_image()
        self.validate_rules()

    def validate_signature_image(self):
        if self.enabled and not self.signature_image:
            frappe.throw("Signature Image is required when Signature Master is enabled.")

    def validate_rules(self):
        for rule in self.rules:
            if not rule.priority or rule.priority < 1:
                frappe.throw("Priority must be a positive integer for Signature Rules.")

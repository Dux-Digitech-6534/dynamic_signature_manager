import frappe

from dynamic_signature_manager.utils.rule_engine import get_matching_signature, is_doctype_configured


SIGNATURE_FIELDNAME = "custom_signature"


def apply_signature_before_save(doc, method=None):
	if is_workflow_update(doc):
		apply_signature(doc, "Workflow Update")
		return

	apply_signature(doc, "Save")


def apply_signature_on_submit(doc, method=None):
	apply_signature(doc, "Submit")


def apply_signature(doc, apply_on):
	if doc.get(SIGNATURE_FIELDNAME):
		return

	if not is_doctype_configured(doc.doctype, apply_on):
		return

	signature = get_matching_signature(doc, apply_on)
	if not signature:
		return

	if not frappe.get_meta(doc.doctype).has_field(SIGNATURE_FIELDNAME):
		frappe.log_error(
			title="Dynamic Signature Manager",
			message=f"{SIGNATURE_FIELDNAME} field missing on {doc.doctype}",
		)
		return

	doc.set(SIGNATURE_FIELDNAME, signature.signature_image)


def is_workflow_update(doc):
	if not doc.get("workflow_state"):
		return False

	try:
		return doc.has_value_changed("workflow_state")
	except Exception:
		return False

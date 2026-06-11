import frappe


VALID_APPLY_ON_EVENTS = {"Save", "Submit", "Workflow Update"}


def is_doctype_configured(doctype, apply_on=None):
	"""Fast guard used by wildcard document hooks."""
	if not doctype:
		return False

	filters = {
		"doctype_name": doctype,
		"enabled": 1,
	}
	if apply_on:
		filters["apply_on"] = apply_on

	return bool(frappe.db.exists("Signature Rule", filters))


def get_matching_signature(doc, apply_on):
	if apply_on not in VALID_APPLY_ON_EVENTS:
		return None

	if not is_doctype_configured(doc.doctype, apply_on):
		return None

	rules = get_candidate_rules(doc.doctype, apply_on)
	user_roles = set(frappe.get_roles(frappe.session.user))

	for rule in rules:
		if rule_matches_document(rule, doc, user_roles):
			return frappe._dict(
				name=rule.parent,
				signature_name=rule.signature_name,
				signature_image=rule.signature_image,
				priority=rule.priority,
			)

	return None


def get_candidate_rules(doctype, apply_on):
	return frappe.db.sql(
		"""
		select
			rule.parent,
			rule.company,
			rule.role,
			rule.workflow_state,
			rule.priority,
			master.signature_name,
			master.signature_image
		from `tabSignature Rule` rule
		inner join `tabSignature Master` master on master.name = rule.parent
		where
			rule.doctype_name = %(doctype)s
			and rule.apply_on = %(apply_on)s
			and rule.enabled = 1
			and master.enabled = 1
			and ifnull(master.signature_image, '') != ''
		order by rule.priority desc, rule.idx asc
		""",
		{"doctype": doctype, "apply_on": apply_on},
		as_dict=True,
	)


def rule_matches_document(rule, doc, user_roles=None):
	user_roles = user_roles or set()

	if rule.company and doc.get("company") != rule.company:
		return False

	if rule.role and rule.role not in user_roles:
		return False

	if rule.workflow_state and doc.get("workflow_state") != rule.workflow_state:
		return False

	return True

app_name = "dynamic_signature_manager"
app_title = "Dynamic Signature Manager"
app_publisher = "Dux Digitech"
app_description = "Reusable signature configuration for Frappe and ERPNext documents"
app_email = "support@duxdigitech.com"
app_license = "MIT"


doc_events = {
	"*": {
		"before_save": "dynamic_signature_manager.utils.signature_assignment.apply_signature_before_save",
		"before_submit": "dynamic_signature_manager.utils.signature_assignment.apply_signature_on_submit",
	}
}

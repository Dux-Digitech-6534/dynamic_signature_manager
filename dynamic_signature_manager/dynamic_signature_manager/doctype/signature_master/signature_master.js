frappe.ui.form.on("Signature Master", {
    refresh(frm) {
        frm.set_query("doctype_name", "rules", () => ({
            filters: {
                istable: 0,
            },
        }));
    },
});

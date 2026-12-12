import frappe
def send_rejection_mail(doc, method):
    if doc.status != "Rejected" or doc.reference_type != "Purchase Receipt":
        return
    email = frappe.db.get_value("Purchase Receipt", doc.reference_name, "custom_supplier_email")
    pdf = frappe.attach_print("Quality Inspection", doc.name)
    frappe.sendmail(
        recipients=[email],
        subject=f"Quality Inspection Failed - {doc.reference_name}",
        message=f"Goods received against {doc.reference_name} failed our quality check. The report is attached.",
        attachments=[pdf],
        reference_doctype=doc.doctype,
        reference_name=doc.name,
        delayed=True
)

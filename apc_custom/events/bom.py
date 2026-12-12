import frappe
def check_print_design(doc,method=None):
    if not doc.custom_is_printing_plate:
        return
    if not doc.custom_print_design_approval:
        frappe.throw("Select print design")
    state=frappe.db.get_value(
        "Print Design Approval",doc.custom_print_design_approval,"workflow_state"
    )
    if state!="Approved":
        frappe.throw("Print Design is not Approved")
        
def get_gsm(item_code):
    item=frappe.get_doc("Item",item_code)
    if not item.custom_paper_details:
        return None
    row=item.custom_paper_details[0]
    if item.custom_is_paper_raw_material:
        return row.roll_gsm
    if row.is_reel:
        return row.reel_gsm
    if row.is_sheet:
        return row.sheet_gsm
    return None

def validate_paper_spec(doc,method=None):
    fg_gsm=get_gsm(doc.item)
    if not fg_gsm:
        return
    for row in doc.items:
        rm_gsm=get_gsm(row.item_code)
        if not rm_gsm:
            continue
        if rm_gsm!=fg_gsm:
            frappe.throw("GSM Mismatch")
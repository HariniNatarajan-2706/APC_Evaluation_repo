import frappe
max_wastage = 2
def check_cutting_yield(doc, method=None):
    if doc.stock_entry_type != "Manufacture":
        return
    produced_qty = doc.fg_completed_qty
    if not produced_qty:
        return
    raw_qty = 0
    for row in doc.items:
        if row.s_warehouse and frappe.db.get_value("Item", row.item_code, "custom_is_paper_raw_material"):
            raw_qty = row.transfer_qty
            break
    if not raw_qty:
        return
    wastage_percent = ((raw_qty - produced_qty) / produced_qty) * 100
    if wastage_percent > max_wastage:
        frappe.throw("Wastage Should be Less than 2 Percentage . Selected Quantity of the raw materils accounts to larger wastage percentage")
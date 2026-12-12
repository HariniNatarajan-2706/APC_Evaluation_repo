import frappe
from frappe.utils import today, add_days
def send_overdue_reminders():
    invoices = frappe.get_all(
        "Sales Invoice",
        filters={
            "docstatus": 1,
            "outstanding_amount": [">", 0],
            "due_date": ["<", today()],
            "contact_email": ["is", "set"],
        },
        or_filters=[
            ["custom_last_reminder_date", "is", "not set"],
            ["custom_last_reminder_date", "<=", add_days(today(), -7)],
        ],
        fields=["name", "customer", "due_date", "outstanding_amount", "contact_email"],
    )
    for inv in invoices:
        frappe.sendmail(
            recipients=inv.contact_email,
            subject=f"Payment Reminder - {inv.name}",
            message=f"Dear {inv.customer},<br><br>Your invoice {inv.name} was due on {inv.due_date}.<br>"
                    f"Outstanding amount: Rs. {inv.outstanding_amount}<br><br>"
                    f"Please arrange the payment.<br><br>Ammu Papers Corporations",
            reference_doctype="Sales Invoice",
            reference_name=inv.name,
        )
        frappe.db.set_value("Sales Invoice", inv.name, "custom_last_reminder_date", today())
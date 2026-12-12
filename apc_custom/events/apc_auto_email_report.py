import frappe
from frappe.email.doctype.auto_email_report import auto_email_report as base
from frappe.email.doctype.auto_email_report.auto_email_report import AutoEmailReport

class APCAutoEmailReport(AutoEmailReport):
    def get_html_table(self, columns=None, data=None):
            date_time = base.global_date_format(base.now()) + " " + base.format_time(base.now())
            report_doctype = frappe.db.get_value("Report", self.report, "ref_doctype")

            return frappe.render_template(
                "apc_custom/templates/emails/apc_auto_email_report.html",
                {
                    "title": self.name,
                    "description": self.description,
                    "date_time": date_time,
                    "columns": columns,
                    "data": data,
                    "report_url": base.get_url_to_report(self.report, self.report_type, report_doctype),
                    "report_name": self.report,
                    "edit_report_settings": base.get_link_to_form("Auto Email Report", self.name),
                },
            )
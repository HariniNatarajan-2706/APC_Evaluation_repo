# APC Custom

A custom Frappe / ERPNext app built for **Ammu Papers Corporations (APC)**, a paper supply and converting business.

## About the business

- APC supplies paper reels and cut sheets (kraft, copier and coated printing paper) to business customers.
- Paper is bought, stored and sold by **GSM** (grammage), width and size, so GSM is tracked on items and BOMs.
- Reels are purchased from suppliers, converted in-house and sold as finished reels or sheets.
- Printed orders need the customer's artwork to be approved before production starts.
- Incoming paper is quality-checked, and rejected lots are sent back to the supplier.
- Sales are on credit, so overdue invoices need regular follow-up, and billing follows Indian GST rules.

## What is already covered by standard ERPNext

- **Selling:** Customer, Sales Order, Sales Invoice, Payment Entry
- **Buying:** Supplier, Purchase Receipt
- **Stock:** Item, Warehouse, Stock Entry, Quality Inspection
- **Manufacturing:** Bill of Materials (BOM), Work Order
- **CRM:** Lead
- **GST compliance:** India Compliance app
- **Platform features used as they are:** Workflow, Roles and Permissions, Auto Email Report, Number Cards and Dashboards, Print Formats

## Customisations done

- **DocTypes:** Print Design Approval, Identification Tag (with item table), Paper Specifications (child table on Item)
- **Custom fields:** Item (paper raw material / paper product flags, paper details), BOM (printing plate, linked design approval), Purchase Receipt (supplier email), Sales Invoice (last reminder date)
- **Workflow, roles and permissions:** approval workflow for Print Design Approval, custom roles for production, sales and warehouse staff, and role-wise document permissions
- **Reports and dashboard:** GSM sales report (query report), owner dashboard with a number card
- **Server scripts (hooks):**
  - BOM: submission needs an approved print design, and GSM of raw material and finished good must match
  - Stock Entry: cutting yield and wastage check
  - Quality Inspection: rejection mail to the supplier
  - Auto Email Report: overridden to use a branded email template
- **Client scripts:** report filters and client-side behaviour for the custom DocTypes
- **Scheduler event:** reminder mails for overdue sales invoices
- **Web page:** design submission page
## Where the customisations live

| Area | Location |
|---|---|
| Hooks, scheduler, fixtures | `apc_custom/hooks.py` |
| BOM checks | `apc_custom/events/bom.py` |
| Stock Entry wastage check | `apc_custom/events/stock_entry.py` |
| Quality Inspection rejection mail | `apc_custom/events/quality_inspection.py` |
| Overdue reminder scheduler | `apc_custom/events/tasks.py` |
| Auto Email Report override and template | `apc_custom/events/apc_auto_email_report.py`, `apc_custom/templates/emails/` |
| DocTypes | `apc_custom/apc_customisations/doctype/` |
| Report | `apc_custom/apc_customisations/report/` |
| Number card and dashboard | `apc_custom/apc_customisations/number_card/`, `apc_custom/apc_customisations/dashboard/` |
| Custom fields and property setters | `apc_custom/apc_customisations/custom/` |
| Workflow, roles, permissions | `apc_custom/fixtures/` |
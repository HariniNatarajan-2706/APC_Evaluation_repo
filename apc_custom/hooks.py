app_name = "apc_custom"
app_title = "APC Custom"
app_publisher = "Harini"
app_description = "App for Customisations"
app_email = "harininatarajan2706@gmail.com"
app_license = "mit"

doc_events = {
    "Quality Inspection": {
        "on_submit": "apc_custom.events.quality_inspection.send_rejection_mail"
    },
    "BOM":{
        "before_submit":[
            "apc_custom.events.bom.check_print_design",
            "apc_custom.events.bom.validate_paper_spec"
        ]
    },
    "Stock Entry": {
        "validate": "apc_custom.events.stock_entry.check_cutting_yield"
    }
}
scheduler_events={
    "* * * * *":[
        "apc_custom.events.tasks.send_overdue_reminders"
    ]
}
override_doctype_class={
    "Auto Email Report":"apc_custom.events.apc_auto_email_report.APCAutoEmailReport"
}

fixtures = [
    {"dt": "Role", "filters": [["name", "in", [
        "apc production manager", "apc sales executive", "apc Warehouse Staff"]]]},
    {"dt": "Workflow State", "filters": [["name", "in", ["Draft", "Pending", "Approved", "Rejected"]]]},
    {"dt": "Workflow Action Master", "filters": [["name", "in", ["Approve", "Reject", "Resubmit", "Send for Approval"]]]},
    {"dt": "Workflow", "filters": [["name", "in", ["APC Print design approval"]]]},
    {"dt": "Custom DocPerm", "filters": [["parent", "in", ["Print Design Approval", "Sales Order"]]]},
    "Client Script",
]
# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "apc_custom",
# 		"logo": "/assets/apc_custom/logo.png",
# 		"title": "APC Custom",
# 		"route": "/apc_custom",
# 		"has_permission": "apc_custom.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `apc_custom/dock/apc_custom/apc_custom.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/apc_custom/css/apc_custom.css"
# app_include_js = "/assets/apc_custom/js/apc_custom.js"

# include js, css files in header of web template
# web_include_css = "/assets/apc_custom/css/apc_custom.css"
# web_include_js = "/assets/apc_custom/js/apc_custom.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "apc_custom/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "apc_custom/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "apc_custom.utils.jinja_methods",
# 	"filters": "apc_custom.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "apc_custom.install.before_install"
# after_install = "apc_custom.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "apc_custom.uninstall.before_uninstall"
# after_uninstall = "apc_custom.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "apc_custom.utils.before_app_install"
# after_app_install = "apc_custom.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "apc_custom.utils.before_app_uninstall"
# after_app_uninstall = "apc_custom.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "apc_custom.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "apc_custom.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["apc_custom.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"apc_custom.tasks.all"
# 	],
# 	"daily": [
# 		"apc_custom.tasks.daily"
# 	],
# 	"hourly": [
# 		"apc_custom.tasks.hourly"
# 	],
# 	"weekly": [
# 		"apc_custom.tasks.weekly"
# 	],
# 	"monthly": [
# 		"apc_custom.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "apc_custom.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "apc_custom.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "apc_custom.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "apc_custom.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["apc_custom.utils.before_request"]
# after_request = ["apc_custom.utils.after_request"]

# Job Events
# ----------
# before_job = ["apc_custom.utils.before_job"]
# after_job = ["apc_custom.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"apc_custom.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


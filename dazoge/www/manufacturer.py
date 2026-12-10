import frappe

from dazoge.catalog import get_manufacturer, get_models

no_cache = 1


def get_context(context):
	slug = frappe.form_dict.get("manufacturer")
	m = get_manufacturer(slug)
	context.no_breadcrumbs = 1
	context.active = "manufacturers"
	context.manufacturer = m
	context.models = get_models(m.name)
	context.title = m.title

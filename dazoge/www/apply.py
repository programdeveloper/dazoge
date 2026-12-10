import frappe

from dazoge.catalog import get_manufacturers, models_json

no_cache = 1


def get_context(context):
	from dazoge.api import CATEGORIES

	context.no_breadcrumbs = 1
	context.title = "განაცხადის შევსება"
	context.active = "cofinance"
	context.manufacturers = get_manufacturers()
	context.models_json = models_json()
	context.categories = CATEGORIES
	context.pre_model = frappe.form_dict.get("model") or ""

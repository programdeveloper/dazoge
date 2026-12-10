import frappe

from dazoge.catalog import get_manufacturer, get_model

no_cache = 1


def get_context(context):
	man = get_manufacturer(frappe.form_dict.get("manufacturer"))
	model = get_model(man.name, frappe.form_dict.get("model"))
	context.no_breadcrumbs = 1
	context.active = "manufacturers"
	context.manufacturer = man
	context.model = model
	context.specs = [s for s in model.specs if (s.value or "").strip()]
	context.title = "%s | %s" % (model.title, man.title)

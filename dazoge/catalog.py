"""Read helpers for the public pages (manufacturers and stove models)."""
import json

import frappe


def money(v):
	try:
		return "{:,.0f}".format(float(v or 0)).replace(",", " ")
	except Exception:
		return str(v)


def get_manufacturers():
	return frappe.get_all(
		"Dazoge Manufacturer",
		filters={"published": 1},
		fields=["name", "title", "slug", "card_image", "phone", "address", "website", "description"],
		order_by="sort_order asc, creation asc",
	)


def get_manufacturer(slug):
	if not frappe.db.exists("Dazoge Manufacturer", {"slug": slug, "published": 1}):
		raise frappe.DoesNotExistError
	return frappe.get_doc("Dazoge Manufacturer", slug)


def get_models(manufacturer=None):
	filters = {"published": 1}
	if manufacturer:
		filters["manufacturer"] = manufacturer
	models = frappe.get_all(
		"Dazoge Stove Model",
		filters=filters,
		fields=["name", "slug", "code", "title", "manufacturer", "price", "old_price", "card_image", "card_box_x", "card_box_y", "card_box_w"],
		order_by="sort_order asc, creation asc",
	)
	for m in models:
		photos = frappe.get_all(
			"Dazoge Stove Photo",
			filters={"parent": m["name"], "parenttype": "Dazoge Stove Model"},
			fields=["image"],
			order_by="idx asc",
		)
		m["photo"] = m.get("card_image") or (photos[0]["image"] if photos else "")
	return models


def get_model(manufacturer, code_slug):
	slug = "%s-%s" % (manufacturer, code_slug.lower())
	if not frappe.db.exists("Dazoge Stove Model", {"slug": slug, "published": 1}):
		raise frappe.DoesNotExistError
	return frappe.get_doc("Dazoge Stove Model", slug)


def models_json():
	"""All published models for the application form (the model list follows the manufacturer)."""
	data = [{"slug": m["slug"], "title": m["title"], "manufacturer": m["manufacturer"]} for m in get_models()]
	return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

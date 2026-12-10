"""Loads the starting catalogue (7 manufacturers, 48 models) from public/catalog/catalog.json.

Runs after every `bench migrate`, but only fills an empty catalogue, so edits made in the
admin are never overwritten.
"""
import json

import frappe


def run():
	if frappe.db.count("Dazoge Manufacturer"):
		return
	path = frappe.get_app_path("dazoge", "public", "catalog", "catalog.json")
	with open(path, encoding="utf-8") as fh:
		data = json.load(fh)

	import os

	logos = frappe.get_app_path("dazoge", "public", "catalog", "logos")
	for m in data["manufacturers"]:
		logo = "/assets/dazoge/catalog/logos/%s.webp" % m["slug"]
		frappe.get_doc({
			"doctype": "Dazoge Manufacturer",
			"title": m["title"], "slug": m["slug"], "sort_order": m["order"], "published": 1,
			"card_image": "/assets/dazoge/catalog/brands/%s.webp" % m["slug"],
			"logo": logo if os.path.exists(os.path.join(logos, m["slug"] + ".webp")) else "",
			"phone": m["phone"], "address": m["address"], "website": m["website"],
		}).insert(ignore_permissions=True)

	for i, x in enumerate(data["models"], 1):
		frappe.get_doc({
			"doctype": "Dazoge Stove Model",
			"manufacturer": x["man"], "code": x["code"], "price": x["price"], "old_price": x["old_price"],
			"sort_order": i, "published": 1,
			"card_image": x.get("card_photo", ""), "card_box_x": x["card_layout"][0], "card_box_y": x["card_layout"][1], "card_box_w": x["card_layout"][2],
			"photos": [{"image": p, "box_x": b[0], "box_y": b[1], "box_w": b[2]} for p, b in zip(x["photos"], x["photo_layout"])],
			"specs": [{"label": s["label"], "value": s["value"]} for s in x["specs"]],
		}).insert(ignore_permissions=True)
	frappe.db.commit()

import frappe

from dazoge.catalog import get_manufacturers

no_cache = 1


def get_context(context):
	context.no_breadcrumbs = 1
	context.title = "დაზოგე ტყე და ფინანსები"
	context.metatags = {"description": "შეიძინე ენერგოეფექტური ღუმელი თანადაფინანსებით. მწარმოებლები, მოდელები და თანადაფინანსების წესები."}
	context.active = ""
	context.manufacturers = get_manufacturers()

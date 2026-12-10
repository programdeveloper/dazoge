import frappe
from frappe.model.document import Document


class DazogeManufacturer(Document):
	def before_naming(self):
		self.prepare()

	def validate(self):
		self.prepare()

	def prepare(self):
		self.slug = frappe.scrub(self.slug or self.title).replace("_", "-")

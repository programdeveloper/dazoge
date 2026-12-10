import frappe
from frappe.model.document import Document


DISPLAY = {"ERGONOMI": "ერგონომი"}


class DazogeStoveModel(Document):
	def before_naming(self):
		# the document name is the slug, so it has to be ready before naming
		self.prepare()

	def validate(self):
		self.prepare()

	def prepare(self):
		code = (self.code or "").strip()
		self.code = code.upper() if code.isascii() else code
		self.slug = "%s-%s" % (self.manufacturer, self.code.lower())
		self.title = "მოდელი - %s" % DISPLAY.get(self.code, self.code)

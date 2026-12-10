import re

import frappe
from frappe.rate_limiter import rate_limit

CATEGORIES = ['პენსიონერი', 'გამყოფი ხაზის მიმდებარე სოფლის მაცხოვრებელი', 'სოციალური მომსახურების სააგენტოს ბენეფიციარი', 'დევნილი / ეკომიგრანტი', 'სახელმწიფო პენსია / სუბსიდია', 'შეზღუდული შესაძლებლობის მქონე პირი', 'მაღალმთიან დასახლებაში მუდმივად მცხოვრები', 'სხვა (მიუთითეთ კომენტარში)', 'არცერთი — 50%-იანი თანადაფინანსება']


@frappe.whitelist(allow_guest=True)
@rate_limit(limit=8, seconds=60 * 60)
def submit_application(full_name=None, personal_id=None, phone=None, email=None, category=None,
		manufacturer=None, model=None, comment=None, consent=None, website_url=None):
	"""Public form: co-financing application. Saved as a Dazoge Application (status: ახალი)."""
	if website_url:  # honeypot field - only bots fill it in
		return {"ok": True}

	full_name = (full_name or "").strip()
	personal_id = re.sub(r"\s+", "", personal_id or "")
	phone = re.sub(r"[^\d+]", "", phone or "")
	if len(full_name) < 3 or len(full_name) > 140:
		frappe.throw("გთხოვთ მიუთითოთ სახელი და გვარი")
	if not re.fullmatch(r"\d{11}", personal_id):
		frappe.throw("პირადი ნომერი უნდა შედგებოდეს 11 ციფრისგან")
	if not re.fullmatch(r"\+?\d{9,13}", phone):
		frappe.throw("გთხოვთ მიუთითოთ სწორი ტელეფონის ნომერი")
	if not frappe.utils.cint(consent):
		frappe.throw("საჭიროა თანხმობა პერსონალური მონაცემების დამუშავებაზე")
	if email and not frappe.utils.validate_email_address(email):
		frappe.throw("ელფოსტა არასწორია")
	if category and category not in CATEGORIES:
		category = None
	if manufacturer and not frappe.db.exists("Dazoge Manufacturer", manufacturer):
		manufacturer = None
	if model and not frappe.db.exists("Dazoge Stove Model", model):
		model = None

	doc = frappe.get_doc({
		"doctype": "Dazoge Application",
		"full_name": full_name, "personal_id": personal_id, "phone": phone, "email": email or "",
		"category": category, "manufacturer": manufacturer, "model": model,
		"comment": (comment or "")[:1000], "consent": 1,
	})
	doc.insert(ignore_permissions=True)
	return {"ok": True}

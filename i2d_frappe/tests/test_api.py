import frappe
from frappe.tests import IntegrationTestCase, set_user

from i2d_frappe import __version__
from i2d_frappe.api import ping

WEBSITE_USER = "i2d-website-user@example.com"


class TestPing(IntegrationTestCase):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		if not frappe.db.exists("User", WEBSITE_USER):
			frappe.get_doc(
				{
					"doctype": "User",
					"email": WEBSITE_USER,
					"first_name": "I2D Website User",
					"user_type": "Website User",
					"send_welcome_email": 0,
				}
			).insert(ignore_permissions=True)

	def test_ping_returns_app_details_for_administrator(self):
		with set_user("Administrator"):
			result = ping()

		self.assertEqual(
			result,
			{"app": "i2d_frappe", "version": __version__, "site": frappe.local.site},
		)

	def test_ping_rejects_user_without_system_manager(self):
		self.assertNotIn("System Manager", frappe.get_roles(WEBSITE_USER))

		with set_user(WEBSITE_USER):
			with self.assertRaises(frappe.PermissionError):
				ping()

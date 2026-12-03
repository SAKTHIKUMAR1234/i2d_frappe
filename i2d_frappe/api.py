import frappe

from i2d_frappe import __version__


@frappe.whitelist()
def ping() -> dict:
	"""Health check for the I2D core: confirms the app is installed and reachable."""
	frappe.only_for("System Manager")
	return {"app": "i2d_frappe", "version": __version__, "site": frappe.local.site}

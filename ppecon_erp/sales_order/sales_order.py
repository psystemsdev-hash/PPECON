
import frappe

def test_message(doc, method=None):
    frappe.msgprint("🟢 Sales Order  is working!")

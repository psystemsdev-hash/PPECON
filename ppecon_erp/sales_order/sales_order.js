frappe.ui.form.on('Sales Order', {
    refresh: function(frm) {
        console.log("Custom Script Loaded ✅");
        frappe.msgprint(__('Delivery Date has been sent: '));
    }
});

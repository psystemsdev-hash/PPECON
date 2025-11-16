import frappe

def send_anniversary_emails():
    # your code
    print("Sending anniversary emails...")

# from frappe.utils import today, format_date

# def send_anniversary_emails():
#     """
#     Send anniversary greeting emails to employees whose date_of_joining matches today's month/day.
#     """
#     current_date = today()
#     # Get month and day in MM-DD format
#     current_month_day = format_date(current_date, "MM-dd")

#     # Fetch employees who joined on this month & day (any year)
#     employees = frappe.db.sql("""
#         SELECT name, employee_name, user_id, date_of_joining
#         FROM `tabEmployee`
#         WHERE DATE_FORMAT(date_of_joining, '%%m-%%d') = %s
#     """, (current_month_day,), as_dict=True)

#     for emp in employees:
#         if emp.user_id:  # Make sure user_id (linked Email) is set
#             send_anniversary_email(emp)


# def send_anniversary_email(emp):
#     """
#     Compose and send the anniversary email.
#     """
#     subject = f"🎉 Work Anniversary Wishes to {emp.employee_name}!"
#     message = f"""
#         <html>
#         <body style="font-family: Arial, sans-serif;">
#             <h2>🎉 Happy Work Anniversary,For Testing Purpost Don't Care {emp.employee_name}!</h2>
#             <p>Today marks another year of your journey with us. Your dedication, hard work, and contributions mean a lot to the team.</p>
#             <p>Wishing you many more successful years ahead with us! 🥳</p>
#         </body>
#         </html>
#     """

#     frappe.sendmail(
#         recipients="altamash@ppecon.com",
#         subject=subject,
#         message=message,
#         delayed=False
#     )

#     frappe.logger().info(f"✅ Anniversary mail sent to {emp.employee_name} ({emp.user_id})")

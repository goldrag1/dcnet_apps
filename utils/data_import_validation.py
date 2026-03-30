"""
Data Import Row Limit Validation for DCNET Apps

Validates that import files do not exceed the maximum row limit (1000 rows)
to ensure system performance and prevent timeouts.
"""

import frappe
from frappe import _

MAX_IMPORT_ROWS = 1000


def validate_import_row_limit(doc, method):
    """
    Validate that import file does not exceed maximum row limit.
    
    This hook is applied globally via doc_events on 'Data Import' doctype.
    It runs during the validate event, after Frappe's built-in set_payload_count()
    has determined the number of rows in the import file.
    
    Args:
        doc: Data Import document
        method: Event method name ("validate")
    """
    if not doc.import_file:
        return
    
    # payload_count is set by DataImport.set_payload_count() before this hook
    if doc.payload_count and doc.payload_count > MAX_IMPORT_ROWS:
        frappe.throw(
            _("Import file contains {0} rows which exceeds the maximum limit of {1} rows. Please split your file into smaller batches.").format(
                frappe.bold(doc.payload_count),
                frappe.bold(MAX_IMPORT_ROWS)
            ),
            title=_("Import Row Limit Exceeded")
        )
